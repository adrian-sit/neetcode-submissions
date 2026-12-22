class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for o in operations:
            if o == "+":
                a = int(stack[-1])
                b = int(stack[-2])
                stack.append(str(a + b))
            elif o == "C":
                stack.pop()
            elif o == "D":
                stack.append(str(int(stack[-1]) * 2))
            else:
                stack.append(o)

        total = 0
        for num in stack:
            total += int(num)

        return total