class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        i=0
        window_sum=0
        max_sum=0
        seen=set()
        for j in range(len(nums)):
            while nums[j] in seen or j-i+1>k:
                window_sum-=nums[i]
                seen.remove(nums[i])
                i+=1
            window_sum+=nums[j]
            seen.add(nums[j])
            if j-i+1==k:
                max_sum=max(max_sum,window_sum)
        return max_sum

        
