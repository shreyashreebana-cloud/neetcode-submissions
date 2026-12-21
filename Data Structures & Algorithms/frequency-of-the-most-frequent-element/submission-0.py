class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        i=0
        window_sum=0
        max_len=0
        for j in range(len(nums)):
            window_sum+=nums[j]
            while((nums[j]*(j-i+1))-window_sum)>k:
                window_sum-=nums[i]
                i+=1
            max_len=max(max_len,j-i+1)
        return max_len
        