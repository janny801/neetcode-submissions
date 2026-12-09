# inputs 
# - rotated ascending array with unique elements

# outputs
# - int, the minimum element in nums
from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        #edge case 1; if nums is empty return 0 
        if not nums: 
            return 0
        #edge case 2; single element array then minimum is the first elemen t
        if len(nums) ==0: 
            return nums[0]
        
        #initialize binary search 
        left = 0 
        right = len(nums)-1

        while left<right: 
            mid = left + (right - left)//2

            if nums[mid] > nums[right]: 
                #if the value at mid is greater then the value on the right (input list is ascending) then the minimum value should be after the midpoint 
                left = mid+1
            else: 
                #if not , minimum is at the mid or to its left 
                right = mid 
        return nums[right]