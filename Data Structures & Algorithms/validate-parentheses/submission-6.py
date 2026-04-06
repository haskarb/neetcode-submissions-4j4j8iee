class Solution:
    def isValid(self, s: str) -> bool:

        if not s or len(s)%2:
            return False

        brackets = {"]":"[", "}":"{", ")":"("}

        stack = []
        for bracket in s:
            print(bracket)
            if bracket in "([{":
                stack.append(bracket)
                # print("A")
            elif bracket in brackets:
                if not stack or stack[-1]!=brackets[bracket]:
                    return False
                stack.pop()
                # else: 

            else:
                return False
        
        return not len(stack)













        