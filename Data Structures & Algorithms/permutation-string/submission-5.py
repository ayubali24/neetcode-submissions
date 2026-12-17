class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Length = len(s1)
        s2Length = len(s2)
        if s1Length > s2Length:
            return False

        s1Freq = [0] * 26
        s2Freq = [0] * 26

        for i in range(s1Length):
            s1Freq[ord(s1[i]) - ord('a')] += 1
            s2Freq[ord(s2[i]) - ord('a')] += 1
        
        if s1Freq == s2Freq:
            return True
        
        for i in range(s1Length, s2Length):
            s2Freq[ord(s2[i - s1Length]) - ord('a')] -= 1
            s2Freq[ord(s2[i]) - ord('a')] += 1
            if s1Freq == s2Freq:
                return True
        
        return False 