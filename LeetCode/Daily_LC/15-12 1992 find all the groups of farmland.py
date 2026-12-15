land=[]
n=int(input())
for _ in range(n):
    land.append(list(map(int,input().split())))

ans=[]
n=len(land)
m=len(land[0])

def dfs(r,c):
    land[r][c]=0
    min_r=max_r=r
    min_c=max_c=c
    for dr,dc in [(0,1),(0,-1),(1,0),(-1,0)]:
        nr=r+dr
        nc=c+dc
        if 0<=nr<n and 0<=nc<m and land[nr][nc]==1:
            a,b,x,y=dfs(nr,nc)
            min_r=min(min_r,a)
            min_c=min(min_c,b)
            max_r=max(max_r,x)
            max_c=max(max_c,y)
    return min_r,max_r,min_c,max_c
for i in range(n):
    for j in range(m):
        if land[i][j]==1:
            ans.append(list(dfs(i,j)))
print(ans)