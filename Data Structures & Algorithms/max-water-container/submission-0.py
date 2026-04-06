class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left = 0
        right = len(heights)-1

        last_area = 0
        while left < right:
            print(left, right)
            current_area = (right-left) * min(heights[left], heights[right])

            if current_area > last_area:
                last_area = current_area

            if heights[left] >= heights[right]:
                right -= 1
            elif heights[left] < heights[right]:
                left += 1

        return last_area