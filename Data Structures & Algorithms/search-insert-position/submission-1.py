class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)
        if target < nums[0]:
            return 0
        while True:
            mid = (l + r) // 2
            if mid == len(nums):
                return mid
            if nums[mid] == target:
                return mid
            elif mid + 1 < len(nums):
                if nums[mid] < target and nums[mid + 1] > target:
                    return mid + 1
            if nums[mid] > target:
                r = mid - 1
            else:
                l = mid + 1