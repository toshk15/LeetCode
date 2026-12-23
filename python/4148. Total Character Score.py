class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d={k:v for k,v in zip(chars,limits)}
        res=0
        for c in word:
            if c in d.keys():
                #print(d)
                if d[c]>0:
                    res+=1
                d[c]-=1
        return res
