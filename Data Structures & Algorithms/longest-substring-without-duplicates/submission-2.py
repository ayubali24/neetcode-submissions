class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        prevSeen = set()
        l = 0
        longestLength = 0

        for r in range(len(s)):
            while s[r] in prevSeen:
                prevSeen.remove(s[l])
                l += 1
            longestLength = max(longestLength, r-l + 1)
            prevSeen.add(s[r])
        
        return longestLength

        