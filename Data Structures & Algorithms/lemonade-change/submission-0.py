class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        count = {5: 0, 10: 0}
        for bill in bills:
            if bill == 20:
                if count[10] > 0:
                    count[10] -= 1
                else:
                    count[5] -= 2
                count[5] -= 1
            elif bill == 10:
                count[10] += 1
                count[5] -= 1
            else:
                count[5] += 1
            if count[5] < 0 or count[10] < 0:
                return False

        return True