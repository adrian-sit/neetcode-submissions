class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i = 0
        res = ""
        while True:
            if i < len(strs[0]):
                cur = strs[0][i]
            else:
                return res
            for s in strs:
                if i < len(s):
                    if s[i] != cur:
                        return res
                else:
                    return res
            res += cur
            i += 1