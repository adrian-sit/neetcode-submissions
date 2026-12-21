class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        k = r = 0
        newnum = 101

        while r < len(nums):
            curr = nums[r]
            if newnum != curr:
                nums[k] = curr
                newnum = curr
                k += 1
            r += 1
            
        for i in range (k, n):
            nums.pop()

        return k
