class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = ""
        while columnNumber >= 1:
            char = chr((columnNumber % 26) + 64)
            if char == "@":
                char = "Z"
            res = char + res
            columnNumber //= 26
            if char == "Z":
                columnNumber -= 1
        return res