class Solution:
    def isValid(self, s: str) -> bool:
        # read s one char by one
        # if s is in left chars, push to stack
        # elif right, compare with last, pop
        # stack empty true | false
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }
        stack = []

        for char in s:
            if char in closeToOpen:
                if stack and stack[-1] == closeToOpen[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        
        return True if not stack else False