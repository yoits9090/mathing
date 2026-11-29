#!/usr/bin/env python3
"""Verify the explicit 23-vertex I3 collision using only graph data."""
from collections import Counter
from itertools import combinations
from hashlib import sha256
import json

N = 23
T1 = [
    (0,1),(1,2),(1,3),(1,4),(1,5),(1,6),(1,7),(7,8),(7,9),(9,10),(10,11),
    (0,12),(12,13),(12,14),(12,15),(15,16),(12,17),(17,18),(12,19),(19,20),(20,21),(20,22),
]
T2 = [
    (0,1),(1,2),(1,3),(1,4),(1,5),(1,6),(6,7),(1,8),(8,9),(9,10),(9,11),
    (0,12),(12,13),(12,14),(12,15),(12,16),(16,17),(12,18),(18,19),(18,20),(20,21),(21,22),
]


def adjacency(n, edges):
    adj = [[] for _ in range(n)]
    for u,v in edges:
        adj[u].append(v); adj[v].append(u)
    return adj


def components(n, edges, deleted=()):
    dead = set(deleted)
    adj = [[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        if i in dead: continue
        adj[u].append(v); adj[v].append(u)
    seen=set(); out=[]
    for s in range(n):
        if s in seen: continue
        seen.add(s); todo=[s]; comp=[]
        while todo:
            u=todo.pop(); comp.append(u)
            for v in adj[u]:
                if v not in seen:
                    seen.add(v); todo.append(v)
        out.append(comp)
    return out


def cut_profile(n, edges, deleted_count_max):
    out=Counter()
    for k in range(deleted_count_max+1):
        for deleted in combinations(range(len(edges)),k):
            shape=tuple(sorted((len(c) for c in components(n,edges,deleted)),reverse=True))
            out[shape]+=1
    return tuple(sorted(out.items()))


def exact_cut_layer(n, edges, deleted_count):
    out=Counter()
    for deleted in combinations(range(len(edges)),deleted_count):
        shape=tuple(sorted((len(c) for c in components(n,edges,deleted)),reverse=True))
        out[shape]+=1
    return out


def hook_polynomial(n, edges):
    # Independent adjacency-based rooted recurrence: F_v=z product_child(1+F_child).
    adj=adjacency(n,edges)
    parent=[-2]*n; parent[0]=-1; children=[[] for _ in range(n)]; order=[0]
    for u in order:
        for v in adj[u]:
            if v==parent[u]: continue
            assert parent[v]==-2
            parent[v]=u; children[u].append(v); order.append(v)
    assert len(order)==n
    def add(a,b):
        out=[0]*max(len(a),len(b))
        for i,x in enumerate(a): out[i]+=x
        for i,x in enumerate(b): out[i]+=x
        return tuple(out)
    def conv(a,b):
        out=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): out[i+j]+=x*y
        return tuple(out)
    f={}
    for u in reversed(order):
        p=(1,)
        for v in children[u]:
            child_f=f[v]
            factor=add((1,),child_f)
            p=conv(p,factor)
        f[u]=(0,)+p
    total=(0,)
    for u in range(n): total=add(total,f[u])
    return total


def direct_connected_count(n, edges, k):
    adj=adjacency(n,edges); count=0
    for subset in combinations(range(n),k):
        allowed=set(subset); seen={subset[0]}; todo=[subset[0]]
        while todo:
            u=todo.pop()
            for v in adj[u]:
                if v in allowed and v not in seen:
                    seen.add(v); todo.append(v)
        if len(seen)==k: count+=1
    return count


def center_components(n, edges, root):
    adj=adjacency(n,edges); seen={root}; sizes=[]
    for s in range(n):
        if s in seen: continue
        seen.add(s); todo=[s]; size=0
        while todo:
            u=todo.pop(); size+=1
            for v in adj[u]:
                if v!=root and v not in seen:
                    seen.add(v); todo.append(v)
        sizes.append(size)
    return tuple(sorted(sizes,reverse=True))


def rooted_branch_multiset(edges, root=0):
    adj=adjacency(N,edges)
    def code(v,parent):
        return tuple(sorted(code(w,v) for w in adj[v] if w!=parent))
    return tuple(sorted(code(w,root) for w in adj[root]))


def main():
    assert len(T1)==len(T2)==N-1
    assert len(components(N,T1))==len(components(N,T2))==1
    cent1=center_components(N,T1,0); cent2=center_components(N,T2,0)
    assert cent1==cent2==(11,11)
    branches1=rooted_branch_multiset(T1); branches2=rooted_branch_multiset(T2)
    assert branches1!=branches2

    profile1=cut_profile(N,T1,2); profile2=cut_profile(N,T2,2)
    hook1=hook_polynomial(N,T1); hook2=hook_polynomial(N,T2)
    assert profile1==profile2
    assert hook1==hook2
    direct_small1=[direct_connected_count(N,T1,k) for k in (3,4)]
    direct_small2=[direct_connected_count(N,T2,k) for k in (3,4)]
    assert direct_small1==direct_small2==[48,100]

    layer4_1=exact_cut_layer(N,T1,3); layer4_2=exact_cut_layer(N,T2,3)
    diff=sorted((lam,layer4_1.get(lam,0),layer4_2.get(lam,0))
                for lam in set(layer4_1)|set(layer4_2)
                if layer4_1.get(lam,0)!=layer4_2.get(lam,0))
    assert diff and diff[0]==((9,7,5,2),2,1)
    # For trees, [p_lambda]X_T=(-1)^(n-length(lambda))*cut_count(lambda).
    lam, count1, count2=diff[0]
    sign=(-1)**(N-len(lam))

    report={
        "order":N,
        "tree_edge_count":len(T1),
        "hub_component_sizes_after_removal":cent1,
        "unique_centroid":0,
        "rooted_branch_multisets_differ":True,
        "rooted_branch_multiset_T1":branches1,
        "rooted_branch_multiset_T2":branches2,
        "I3_cut_profiles_equal":True,
        "nonzero_cut_partition_coordinates":len(profile1),
        "cut_profile_length_le_3":profile1,
        "I3_hook_polynomials_equal":True,
        "hook_polynomial":hook1,
        "direct_connected_subset_counts_s3_s4":direct_small1,
        "first_length_4_cut_difference":{
            "partition":lam,"deleted_edge_sets_T1":count1,"deleted_edge_sets_T2":count2,
            "stanley_power_sum_sign":sign,
            "coefficient_T1":sign*count1,"coefficient_T2":sign*count2,
        },
        "all_length_4_cut_differences":diff,
        "edge_lists":{"T1":T1,"T2":T2},
    }
    report["cut_profile_sha256"]=sha256(json.dumps(profile1,separators=(",",":")).encode()).hexdigest()
    print(json.dumps(report,separators=(",",":")))

if __name__=="__main__": main()
