class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        l=[0]*26
        for i in s:
            l[ord(i)-97]+=1
        l.sort()
        print(l)
        d=0
        res=0
        for i in l:
            if i!=0:
                d+=1
        print(d)    
        if d<=k:
            return 0
        else:
            for i in l:
                if d<=k:
                    break
                elif i!=0:
                    res+=i
                    d-=1
        
        return res



