class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operand1 = 0
        operand2 = 0
        currRes = 0

        operators = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: int(a / b)
        }
  
        

        stk = []

        for token in tokens:
            if token not in operators:
                stk.append(token)
            else:
                operand2 = int(stk.pop())
                operand1 = int(stk.pop())
                currRes = operators[token](operand1, operand2)
                stk.append(currRes)
        finalResult = int(stk[0])
        print(stk)
        return finalResult