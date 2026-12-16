class Solution:
    def hammingWeight(self, n: int) -> int:
        count=0
        res=0
        while n>0:
            res=n&1
            if res==1:
                count+=1
            n=n>>1
        return count

