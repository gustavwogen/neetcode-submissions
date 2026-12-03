class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self._build_heap(nums)
        i = len(nums) - 1
        while i > 0:
            nums[0], nums[i] = nums[i], nums[0]
            self._heapify(nums, i, 0)
            i -= 1
            
        return nums

    def _heapify(self, arr, n, i):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and arr[left] > arr[largest]:
            largest = left

        if right < n and arr[right] > arr[largest]:
            largest = right

        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            self._heapify(arr, n, largest)

    def _build_heap(self, arr):
        n = len(arr)
        start = n // 2 - 1
        for i in range(start, -1, -1):
            self._heapify(arr, n, i)