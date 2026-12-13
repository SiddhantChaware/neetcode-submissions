class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = 0
        left = 0
        right = len(heights)-1
        while left < right:
            l = min(heights[left],heights[right])
            b = right - left
            area = max(area,l*b)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return area