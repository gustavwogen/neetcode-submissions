class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        idx = m + n - 1
        idx1 = m-1
        idx2 = n-1
        while idx1 >= 0 or idx2 >= 0:
            num1 = float("-inf") if idx1 < 0 else nums1[idx1]
            num2 = float("-inf") if idx2 < 0 else nums2[idx2]
            if num1 >= num2:
                nums1[idx] = num1
                idx1 -= 1
            else:
                nums1[idx] = num2
                idx2 -= 1
            idx -= 1