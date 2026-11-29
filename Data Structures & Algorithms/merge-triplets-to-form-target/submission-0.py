class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        cur = [1, 1, 1]
        for trip in triplets:
            if [max(cur[0], trip[0]), max(cur[1], trip[1]), max(cur[2], trip[2])] == target:
                return True
            if trip[0] <= target[0] and trip[1] <= target[1] and trip[2] <= target[2]:
                cur = [max(cur[0], trip[0]), max(cur[1], trip[1]), max(cur[2], trip[2])]

        return False