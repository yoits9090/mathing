"""Vary legal incidence assignments while preserving original edges and weights."""
import heapq
import inspect
from itertools import permutations
import sys
import textwrap
sys.dont_write_bytecode=True
import check as serial
ref=serial.ref


def role_order(mode,i):
    if mode=='alternating':
        return 'TEO' if i%2==0 else 'TOE'
    if mode=='last-good':
        return 'TEO' if i==24 else 'TOE'
    return mode


def permute(data,mode):
    slots=data['slots']
    ids=list(range(data['N']))
    for b in range(data['blocks']):
        for k in range(data['copies']):
            y=b*data['vertices']+k*(data['a']+data['h'])+data['a']
            for i in range(data['h']):
                old=slots[y+i]
                order=role_order(mode,i+1)
                for p,role in enumerate('TEO'):
                    ids[old[p]]=old[order.index(role)]
    # Rebuild the cross edges. Slot cycles keep their original orientation.
    adj=[[] for _ in ids]
    for cycle in slots:
        for i,u in enumerate(cycle):
            internal=int(len(cycle)>1)
            if internal:
                adj[u].append((cycle[(i+1)%len(cycle)],0))
            for v,w in data['adj'][u][internal:]:
                adj[ids[u]].append((ids[v],w))
    return adj


def verify(m,dense,mode):
    d=serial.instance(m,dense)
    if mode=='reverse-input':
        _,adj,slots=ref.degree_reduce(d['n'],list(reversed(d['edges'])),d['delta'])
    else:
        adj=permute(d,mode)
        slots=d['slots']
    def cross(u,v):
        return next((x,y) for x in slots[u] for y,w in adj[x] if y in slots[v])

    h,a,t,T=d['h'],d['a'],d['t'],d['T']
    patterns=[]
    heads=[slots[0][0]]
    for b in range(d['blocks']):
        start=b*d['vertices']
        pattern=[]
        for k in range(d['copies']):
            s0=start+k*(a+h)
            cy=s0+a
            good=[]
            for i in range(h):
                x=cy+i
                entry=cross(x-1,x)[1]
                expensive=cross(s0+i,x)[1]
                out=cross(x,x+1)[0]
                assert len({entry,expensive,out})==3
                good.append(adj[entry][0][0]==expensive)
            pattern.extend([(T,None),(3*h,None)])
            for i in range(t,h,t): # one-based first expensive record
                j=next((p for p in range(i,i+t) if good[p-1]),None)
                if j is None:
                    pattern.append((t,t))
                else:
                    pattern.append((j-i+2+3*(h-j),j-i+3+4*(h-j)))
        pattern.extend([(T,None)]*(d['pad']//T))
        patterns.append(pattern)
        nexthead=(b+1)*d['vertices']
        heads.append(cross(nexthead-1,nexthead)[1])

    class Observer(serial.Audit):
        def bmssp(self,B,S,level):
            if level==1 and len(S)==1 and S[0] in self.heads:
                self.pattern=patterns[self.heads[S[0]]]
            return super().bmssp(B,S,level)

    src=textwrap.dedent(inspect.getsource(ref.Solver.bmssp))
    for old,new in [('while len(U) <= limit','while len(U_set) <= limit'),
                    ('        si_keys, b_i = ds.pull()','        self.start(level)\n        si_keys, b_i = ds.pull()'),
                    ('        J.clear()','        J.clear()\n        self.end(level,u_i)'),
                    ('return b_prime, U, ds','return b_prime, list(dict.fromkeys(U)), ds')]:
        assert src.count(old)==1
        src=src.replace(old,new)
    ns=dict(vars(ref))
    exec(src,ns)
    s=Observer(len(adj),adj,t,d['k'])
    s.body=ns['bmssp'].__get__(s,Observer)
    s.heads={v:b for b,v in enumerate(heads[:-1])}
    s.nextheads=heads[1:];s.done=[];s.upper={}
    s.block_slots=2*d['cost'];s.measured=0;s.branch=s.in_base=s.counting=False
    s.d[heads[0]]=(0,0,heads[0],-1)
    c,z,q=s.bmssp(ref.LABEL_INF,[heads[0]],d['level'])
    assert c==ref.LABEL_INF and not q.map and len(set(z))==len(adj)
    truth=[ref.LABEL_INF]*len(adj)
    truth[heads[0]]=(0,0,heads[0],-1)
    pq=[truth[heads[0]]]
    while pq:
        du=heapq.heappop(pq)
        u=du[2]
        if truth[u]!=du: continue
        for v,w in adj[u]:
            candidate=(du[0]+w,du[1]+1,v,u)
            if candidate<truth[v]:
                truth[v]=candidate
                heapq.heappush(pq,candidate)
    assert s.d==truth and len(s.done)==d['blocks']
    print(m,'density12',dense,mode,'combs',len(s.done)*d['copies'],'repeat scans per pass',s.measured,'upper resets',s.upper)


if __name__=='__main__':
    for mode in [''.join(p) for p in permutations('TEO')]+['alternating','last-good','reverse-input']:
        verify(16384,False,mode)
    for mode in ['TEO','reverse-input']:
        verify(98304,True,mode)
    verify(98304,False,'reverse-input')
