class Solution:
    def numRookCaptures(self, board: list[list[str]]) -> int:
        dir=[(1,0),(0,1),(-1,0),(0,-1)]
        c=0
        for i in range(8):
            for j in range(8):
                if board[i][j]=="R":
                    cx,cy=i,j
        for i,j in dir:
            x=i+cx
            y=j+cy
            while 0<=x<8 and 0<=y<8:
                if board[x][y]=="p":
                    c+=1
                    break
                if board[x][y]=="B":
                    break
                x+=i
                y+=j
        return c
