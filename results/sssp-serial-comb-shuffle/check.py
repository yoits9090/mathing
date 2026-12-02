"""Check every designed block boundary, including the last base rescan."""
import heapq
import inspect
import sys
import textwrap
sys.dont_write_bytecode=True
import pinned_ref as ref


def instance(m,dense):
    t=ref.choose_params(m,m,2*m)[1]
    assert t>=5 and t%2==1
    r=t*t//4
    r-=(r+1)%2
    h=r*t-1
    T=t**3+1
    a=(T-h)//2
    g=T+3*h
    limit=t**3*2**t
    copies=limit//g
    pad=T*((limit-copies*g)//T+1)
    vertices=copies*(a+h)+pad//2
    cost=vertices+copies*h
    blocks=m//(24*cost) if dense else (m-1)//cost
    edges=[]
    G=h+30
    for b in range(blocks):
        for k in range(copies):
            s=b*vertices+k*(a+h)
            edges.extend((s+i,s+i+1,0) for i in range(a-1))
            y=s+a
            edges.append((y-1,y,1))
            for i in range(h):
                edges.append((s+i,y+i,11+i))
                if i+1<h:
                    edges.append((y+i,y+i+1,0))
            edges.append((y+h-1,y+h,G))
        u=(b+1)*vertices-pad//2
        edges.extend((u+i,u+i+1,0) for i in range(pad//2))
    u=blocks*vertices
    tail=m-len(edges)
    n=m//12 if dense else u+tail
    assert u<n
    edges.extend((v,v+1,0) for v in range(u,n-1))
    edges.append((n-1,0,G))
    if dense:
        # Fill from within the suffix. Each cyclic offset creates disjoint pairs.
        width=n-u
        for gap in range(2,width):
            take=min(width,m-len(edges))
            edges.extend((u+i,u+(i+gap)%width,1) for i in range(take))
            if len(edges)==m:
                break
    assert len(edges)==m
    delta=ref.choose_params(n,m,0)[0]
    N,adj,slots=ref.degree_reduce(n,edges,delta)
    assert delta==3 and N==2*m
    _,tt,k,level=ref.choose_params(n,m,N)
    assert tt==t
    return locals()


class Audit(ref.Solver):
    def base_case(self,B,S):
        self.in_base=True
        _,z,h=super().base_case(B,S)
        self.in_base=False
        return min([B]+list(h.map.values())),z,h

    def relax(self,u,v,w,B):
        if self.counting:
            self.scans[int(not self.in_base)]+=1
        return super().relax(u,v,w,B)

    def bmssp(self,B,S,level):
        block=self.heads.get(S[0]) if len(S)==1 else None
        tracked=level==1 and block is not None
        if tracked:
            assert B==ref.LABEL_INF and block==len(self.done)
            self.branch=True
            self.index=0
        result=self.body(B,S,level)
        if tracked:
            self.branch=False
            c,z,h=result
            nexthead=self.nextheads[block]
            assert set(h.map)=={nexthead} and c==h.map[nexthead]==self.d[nexthead]
            assert len(set(z))==self.block_slots
            assert self.index==len(self.pattern)
            self.done.append(block)
        if level>=2 and result[2].map and set(result[2].map).issubset(self.heads):
            assert len(result[2].map)==1
            self.upper[level]=self.upper.get(level,0)+1
        return result

    def start(self,level):
        if level==1 and self.branch:
            self.scans=[0,0]
            self.counting=True

    def end(self,level,z):
        if level==1 and self.counting:
            self.counting=False
            size,repeat=self.pattern[self.index]
            assert len(z)==size
            if repeat is not None:
                assert self.scans==[repeat,repeat]
                self.measured+=self.scans[0]
            self.index+=1


def run(m,dense=False):
    data=instance(m,dense)
    t,k,level=(data[x] for x in ('t','k','level'))
    adj=data['adj']
    s=Audit(len(adj),adj,t,k)
    s.scans=[0,0];s.in_base=s.counting=s.branch=False
    s.measured=0;s.done=[];s.upper={}
    starts=[data['slots'][i*data['vertices']][0] for i in range(data['blocks']+1)]
    s.heads={u:b for b,u in enumerate(starts[:-1])}
    s.nextheads=starts[1:]
    T,h,r=(data[x] for x in ('T','h','r'))
    pattern=[(T,None),(3*h,None)]
    for batch in range(1,r):
        i=t*batch
        pattern.append((3*(h-i)+2,4*(h-i)+3))
    s.pattern=pattern*data['copies']+[(T,None)]*(data['pad']//T)
    s.block_slots=2*data['cost']
    src=textwrap.dedent(inspect.getsource(ref.Solver.bmssp))
    for old,new in [('while len(U) <= limit','while len(U_set) <= limit'),
                    ('        si_keys, b_i = ds.pull()', '        self.start(level)\n        si_keys, b_i = ds.pull()'),
                    ('        J.clear()', '        J.clear()\n        self.end(level,u_i)'),
                    ('return b_prime, U, ds','return b_prime, list(dict.fromkeys(U)), ds')]:
        assert src.count(old)==1
        src=src.replace(old,new)
    ns=dict(vars(ref))
    exec(src,ns)
    s.body=ns['bmssp'].__get__(s,Audit)
    s.d[0]=(0,0,0,-1)
    c,z,hd=s.bmssp(ref.LABEL_INF,[0],level)
    assert c==ref.LABEL_INF and not hd.map and len(set(z))==len(adj)
    truth=[ref.LABEL_INF]*len(adj)
    truth[0]=(0,0,0,-1)
    heap=[truth[0]]
    while heap:
        du=heapq.heappop(heap)
        u=du[2]
        if truth[u]!=du: continue
        for v,w in adj[u]:
            trial=(du[0]+w,du[1]+1,v,u)
            if trial<truth[v]:
                truth[v]=trial
                heapq.heappush(heap,trial)
    assert truth==s.d and len(s.done)==data['blocks']
    print('m,n,N',data['m'],data['n'],len(adj),'t,k,level',t,k,level,'copies/block',data['copies'],
          'block edges',data['cost'],'pad slots',data['pad'],'complete blocks',len(s.done),
          'remaining edges',data['tail'],'base repeat scans',s.measured,'parent repeat scans',s.measured,'upper resets',s.upper)

if __name__=='__main__':
    run(16384)
    run(98304)
    run(98304,True)
