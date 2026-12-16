class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = {}
        for c in s1:
            freq[c] = freq.get(c, 0) + 1
        
        r = 0

        for l in range(len(s2)):
            r = l
            tempFreq = freq.copy()
            while r < len(s2) and s2[r] in tempFreq:
                tempFreq[s2[r]] -= 1
                if tempFreq[s2[r]] == 0:
                    del tempFreq[s2[r]]
                    if not tempFreq:
                        return True
                r += 1
            
        return False
