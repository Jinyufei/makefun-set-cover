import sys
sys.setrecursionlimit(10000)
data=list(map(int,sys.stdin.buffer.read().split()))
it=iter(data);out=[]
try:t=next(it)
except StopIteration:t=0
for _ in range(t):
    u=next(it);m=next(it);sets=[]
    for __ in range(m):
        k=next(it);mask=0
        for ___ in range(k):mask|=1<<next(it)
        if mask:sets.append(mask)
    full=(1<<u)-1
    sets=list(dict.fromkeys(sets))
    sets=[a for a in sets if not any(a!=b and a|b==b for b in sets)]
    union=0
    for a in sets:union|=a
    if union!=full:
        out.append('-1');continue
    cov=0;cnt=0
    while cov!=full:
        b=max(sets,key=lambda a:(a&~cov).bit_count())
        cov|=b;cnt+=1
    best=[cnt]
    maxsz=max(a.bit_count() for a in sets)
    seen={}
    def dfs(cov,cnt):
        if cnt>=best[0]:return
        if cov==full:
            best[0]=cnt;return
        rem=full&~cov
        if cnt+(rem.bit_count()+maxsz-1)//maxsz>=best[0]:return
        if seen.get(cov,10**9)<=cnt:return
        seen[cov]=cnt
        e=(rem&-rem).bit_length()-1
        cands=[a for a in sets if a>>e&1]
        cands.sort(key=lambda a:-(a&rem).bit_count())
        for a in cands:dfs(cov|a,cnt+1)
    dfs(0,0)
    out.append(str(best[0]))
sys.stdout.write('\n'.join(out)+('\n' if out else ''))
