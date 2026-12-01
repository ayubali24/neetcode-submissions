class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            "{" : "}",
            "(" : ")",
            "[" : "]"
        }
        
        stk = []

        for c in s:
            if c in brackets:
                stk.append(c)
                continue
            
            if not stk or brackets[stk.pop()] != c:
                return False
        
        return not stk