class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        x,y = edges[0]
        c=0
        for n in edges:
            if x in n:
                c+=1
                if c==len(edges):
                    return x
        return y
