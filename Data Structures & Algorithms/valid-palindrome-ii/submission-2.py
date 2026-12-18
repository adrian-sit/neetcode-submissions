class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        while l <= r:
            if s[l] != s[r]:
                ll = l + 1
                rr = r
                while ll <= rr:
                    if s[ll] != s[rr]:
                        break
                    ll += 1
                    rr -= 1
                if ll > rr:
                    return True
                ll = l
                rr = r - 1
                while ll <= rr:
                    if s[ll] != s[rr]:
                        return False
                    ll += 1
                    rr -= 1
            l += 1
            r -= 1
        return True
                    
            