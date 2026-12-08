class Solution:
    def isValid(self, s: str) -> bool:
        openToClose = {"]": "[", ")": "(", "}": "{"}
        stack = []

        for c in s:
            # if char is a closing parenthesis
            if c in openToClose:
                # verify if stack is not empty and last value on the stack is matching open parenthesis
                if stack and stack[-1] == openToClose[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False 