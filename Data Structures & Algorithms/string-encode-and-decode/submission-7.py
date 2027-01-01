class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for s in strs:
            res.append(str(len(s)) + "#" + s)
        
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1
            # 5#hello2#hi
            # 012345678910
            length = int(s[i:j])
            string = s[j+1:length+1+j]
            res.append(string)
            i = length + 1 + j
        
        return res
