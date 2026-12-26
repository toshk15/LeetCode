class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        cols=len(land[0])
        rows=len(land)
        res=[]
        def bfs(i,j):
            dir=[[1,0],[0,1],[-1,0],[0,-1]]
            las_pos=[i,j]
            q=deque()
            q.append((i,j))
            land[i][j]=0
            while q:
                i,j=q.popleft()
                las_pos=[i,j]
                for x,y in dir:
                    xx=i+x
                    yy=j+y
                    if xx<0 or xx==rows or yy<0 or yy==cols or land[xx][yy]==0:
                        continue
                    land[xx][yy]=0
                    q.append((xx,yy))
            return las_pos
                    
                 
        for i in range(rows):
            for j in range(cols):
                if land[i][j]==1:
                    res.append([i,j]+bfs(i,j))
        return res
                    
        
