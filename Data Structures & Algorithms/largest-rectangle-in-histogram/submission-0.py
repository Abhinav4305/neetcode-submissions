class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stk = []
        max_area = 0
        n = len(heights)

        for i in range(n + 1):
            while stk and (i == n or heights[stk[-1]] >= heights[i]):
                height = heights[stk.pop()]

                width = i if not stk else i - stk[-1] - 1

                max_area = max(max_area, height * width)

            stk.append(i)
        return max_area