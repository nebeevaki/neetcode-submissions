class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        if sum(nums) < target:
            return 0

        left = 0
        res = 100001
        now = 0
        
        for right in range(len(nums)):
            now += nums[right]
            while left <= right and now >= target:
                res = min(res, right - left + 1)
                now -= nums[left]
                left += 1
            
        return res