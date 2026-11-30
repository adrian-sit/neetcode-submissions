class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        cur = [1, 1, 1]
        for trip in triplets:
            [c0, c1, c2] = cur
            [t0, t1, t2] = trip
            if [max(c0, t0), max(c1, t1), max(c2, t2)] == target:
                return True
            if t0 <= target[0] and t1 <= target[1] and t2 <= target[2]:
                cur = [max(c0, t0), max(c1, t1), max(c2, t2)]

        return False