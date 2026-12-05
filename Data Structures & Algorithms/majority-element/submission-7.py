class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = {}
        majorityElement = 0
        currentCount = 0
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
            if freq[num] > len(nums) // 2:
                return num
        
        # for num, count in freq.items():
        #     if count > currentCount:
        #         majorityElement = num
        #         currentCount = count

        # return majorityElement
        
