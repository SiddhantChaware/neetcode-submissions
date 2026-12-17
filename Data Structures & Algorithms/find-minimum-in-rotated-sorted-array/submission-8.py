class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = float('inf')
        start = 0
        end = len(nums)-1

        while start <= end:
            mid = start + (end - start)//2
            if nums[start] <= nums[mid]:
                res = min(nums[start],res)
                start = mid + 1
            else:
                res = min(nums[mid],res)
                end = mid - 1

        return res