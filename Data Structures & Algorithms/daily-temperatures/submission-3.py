class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] * n
        stkk = []

        for i, t in enumerate(temperatures):
            while stkk and t > stkk[-1][0]:
                temp, index = stkk.pop()
                res[index] = (i - index)
            stkk.append([t, i])
        
        return res
