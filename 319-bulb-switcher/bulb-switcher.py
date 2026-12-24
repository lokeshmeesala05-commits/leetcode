class Solution:
    def bulbSwitch(self, n: int) -> int:
        if n==0:
            return 0
        cnt=0    
        for i in range(1,n+1):
            if i*i <= n:
                cnt+=1
            else:
                break    
        return cnt


        