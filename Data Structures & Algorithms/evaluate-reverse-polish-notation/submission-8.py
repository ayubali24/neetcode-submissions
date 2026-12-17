class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stkk = []
        res = 0
        for token in tokens:
            if token == "+":
                a, b = stkk.pop(), stkk.pop()
                stkk.append(a + b)
            elif token == "-":
                b, a = stkk.pop(), stkk.pop()
                stkk.append(a - b)
            elif token == "*":
                a, b = stkk.pop(), stkk.pop()
                stkk.append(a * b)
            elif token == "/":
                b, a = stkk.pop(), stkk.pop()
                stkk.append(int(a / b))
            else:
                stkk.append(int(token))
        
        return stkk[0]