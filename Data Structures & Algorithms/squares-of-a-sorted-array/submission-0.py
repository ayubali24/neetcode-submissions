class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l, r = 0, len(nums) - 1
        res = [0] * len(nums)
        while l <= r:
            leftNum = nums[l] ** 2
            rightNum = nums[r] ** 2
            if leftNum > rightNum:
                res[r-l] = leftNum
                l += 1
            else:
                res[r-l] = rightNum
                r -= 1

        return res