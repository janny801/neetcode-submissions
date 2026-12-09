from typing import List
class Solution:
    def findMin(self, nums: List[int]) -> int:
        if not nums: 
            return 0 
        if len(nums) ==1: 
            return nums[0]
        left = 0
        right = len(nums)-1
        while left<right: 
            mid = left + (right - left)//2

            #if nums[mid] is greater than  nums[right] the minimum element is after the midpoint so we search the right half 
            if nums[mid] > nums[right]: 
                left = mid +1
            else: 
                #nums[mid] is less than or equal to nums[right] so the minimum is at mid or to its left 
                right = mid
        return nums[left]