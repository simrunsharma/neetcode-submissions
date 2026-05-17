class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_areas = []
        for i,a in enumerate(heights):
            l = i
            r = i + 1
            print("this is FIRST left",l)
            print("this is FIRST right",r)
            while r < len(heights):
                width = r - l
                print("this is width",width)
                height = min(heights[l],heights[r])
                area = width * height
                max_areas.append(area)
                print("this is area",area)
                r +=1
            print("this is left",l)
            print("this is right",r)
        return max(max_areas)