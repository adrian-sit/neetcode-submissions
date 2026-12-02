class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = []
        star_stack = []

        for i, c in enumerate(s):
            if c == "(":
                stack.append(i)
            elif c == "*":
                star_stack.append(i)
            elif stack:
                stack.pop()
            elif star_stack:
                star_stack.pop()
            else:
                return False

        while stack and star_stack:
            if stack.pop() > star_stack.pop():
                return False

        return not stack


