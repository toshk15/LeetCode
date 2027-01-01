class Solution:
    def sortVowels(self, s: str) -> str:
        c=defaultdict(int)
        vowels=["a","e","i","o","u"]
        sv=set()
        res=[]
        ns=""
        for ch in s:
            if ch not in vowels:
                continue
            res.append(ch)
            c[ch]+=1
        cv=Counter(res)
        res=sorted(cv.items(), key=lambda x:x[1],reverse=True)
        for x,y in res:
            ns+=x*y
        i=0
        sl=list(s)
        for k,v in enumerate(sl):
            if v not in vowels:
                continue
            sl[k]=ns[i]
            i+=1
        return "".join(sl)
                
