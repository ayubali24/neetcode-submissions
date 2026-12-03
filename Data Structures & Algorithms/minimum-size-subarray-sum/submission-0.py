class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        r = 0
        minLength = float('inf')
        currSum = 0
        for l in range(n):
            while r < n:
                if currSum >= target:
                    length = (r-l)
                    print(currSum, length)
                    minLength = min(minLength, length)
                    currSum -= nums[l]
                    break
                else:
                    currSum += nums[r]
                    r+=1
            
            if r>=n:
                if currSum >= target:
                    length = (r-l)
                    minLength = min(minLength, length)
                    currSum -= nums[l]

        if minLength == float('inf'):
            return 0
        else:
            return minLength
        