class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        if not digits:
            return []

        digit_map = {
        "2": ["a", "b", "c"],
        "3": ["d", "e", "f"],
        "4": ["g", "h", "i"],
        "5": ["j", "k", "l"],
        "6": ["m", "n", "o"],
        "7": ["p", "q", "r", "s"],
        "8": ["t", "u", "v"],
        "9": ["w", "x", "y", "z"],
        }

        res = []

        def dfs(cur_string, digits):
            cur = digits[0]
            for c in digit_map[cur]:
                combination = cur_string + c
                if len(digits) == 1:
                    res.append(combination)
                else:
                    dfs(combination, digits[1:])

        dfs("", digits)

        return res