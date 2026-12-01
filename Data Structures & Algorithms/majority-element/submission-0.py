class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        maxVal = max(nums)

        buckets = [[] for i in range(len(nums) + 1)]

        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        for num, count in freq.items():
            buckets[count].append(num)
        
        print('yo', buckets)
        majorityElement = 0
        for i in range(len(nums), -1, -1):
            if buckets[i]:
                return buckets[i][0]
                # return buckets[i][0]
        
