class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best_area = 0
        for i in range(len(heights)):
            

            l,r = i, len(heights)-1

            while l < r :
                print("l",l,"r",r)
                width = r-l
                print('width',width)
                height = min(heights[l],heights[r])
                print('height',height)
                area = width * height 
                print('area', area)
                if area > best_area:
                    best_area = area
                print("best area", best_area)
                
                r-=1
                

            
        return best_area