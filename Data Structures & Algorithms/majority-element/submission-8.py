class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        majorityElement = nums[0]
        count = 0

        for num in nums:
            if num == majorityElement:
                count += 1
            else:
                count -= 1
                if count == 0:
                    print("yo", num)
                    majorityElement = num
                    count += 1

        return majorityElement