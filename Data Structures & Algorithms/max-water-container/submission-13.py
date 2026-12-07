class Solution:
    def maxArea(self, heights: List[int]) -> int:

        #edge case 1; fewer than 2 bars cannot form a container -> return 0 
        if not heights or len(heights)<2:
            return 0 

        left = 0 
        right = len(heights) -1

        maxwater = 0
        while left<right: 
            currentwidth = right - left

            #determine limiting height (shorter of the two bars 
            if heights[left]<heights[right]: 
                limitingheight = heights[left]
            else: 
                limitingheight = heights[right]

            currentwater= currentwidth * limitingheight #water stored by the current pair of bars 

            if currentwater> maxwater: 
                maxwater = currentwater

            #check which bar is currently shorter and move that pointer inward
            if heights[left]< heights[right]: 
                left+=1
            else: 
                right -=1
        return maxwater


        