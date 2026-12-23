class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        res=0
        c=Counter(s)
        vals=list(c.values())
        vals.sort(reverse="True")
        while len(vals)>k:
            res+=vals.pop()
        return res
            
        
        
