class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        r = 0
        minLength = float('inf')
        currSum = 0
        for l in range(n):
            while r < n and currSum < target:
                currSum += nums[r]
                r+=1
            
            if currSum >= target:
                length = (r-l)
                minLength = min(minLength, length)
                currSum -= nums[l]
            else:
                break

        return 0 if minLength == float('inf') else minLength
        