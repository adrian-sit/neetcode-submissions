class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        ptr_1 = m - 1
        ptr_2 = n - 1
        curr = len(nums1) - 1
        while curr >= 0:
            if ptr_2 >= 0 and ptr_1 >= 0:
                if nums2[ptr_2] > nums1[ptr_1]:
                    nums1[curr] = nums2[ptr_2]
                    ptr_2 -= 1
                else:
                    nums1[curr] = nums1[ptr_1]
                    ptr_1 -= 1
            elif ptr_1 >= 0:
                nums1[curr] = nums1[ptr_1]
                ptr_1 -= 1
            elif ptr_2 >= 0:
                nums1[curr] = nums2[ptr_2]
                ptr_2 -= 1
            curr -= 1