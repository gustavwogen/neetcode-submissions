class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k

        def quick_select(left, right):
            pivot_idx = self._median_of_three(nums, left, right)
            pivot_element = nums[pivot_idx]
            nums[pivot_idx], nums[right] = nums[right], nums[pivot_idx]

            swap_idx = left
            i = left

            while i < right:
                if nums[i] <= pivot_element:
                    nums[i], nums[swap_idx] = nums[swap_idx], nums[i]
                    swap_idx += 1
                i += 1

            nums[swap_idx], nums[right] = nums[right], nums[swap_idx]

            return swap_idx

        left, right = 0, len(nums) - 1
        while left <= right:
            pivot_idx = quick_select(left, right)
            if pivot_idx == k:
                return nums[pivot_idx]
            elif pivot_idx < k:
                left = pivot_idx + 1
            else:
                right = pivot_idx - 1

    def _median_of_three(self, nums, left, right):
        mid = left + (right - left) // 2
        
        if nums[left] >= nums[mid]:
            nums[mid], nums[left] = nums[left], nums[mid]
        if nums[mid] >= nums[right]:
            nums[mid], nums[right] = nums[right], nums[mid]
        if nums[left] >= nums[right]:
            nums[left], nums[right] = nums[right], nums[left]
            
        return mid