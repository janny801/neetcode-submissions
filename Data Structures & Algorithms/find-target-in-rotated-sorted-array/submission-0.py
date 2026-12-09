# inputs
#     - rotated ascending order array with unique elements
#     - target; value to search for in nums 

# outputs
#     - int; index of the target in nums or -1 if not present 


from typing import List
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #edge case 1; empty array 
        if not nums: 
            return -1
        #edge case 2; single element array -> chekc if it is the target value 
        if len(nums)==1: 
            if nums[0]==target: 
                return 0
            else: 
                return -1
        left = 0
        right = len(nums)-1

        while left<=right: 
            mid = left + (right - left)//2

            if nums[mid]==target: 
                return mid 
            
            if nums[left]<= nums[mid]: 
                #check if the left half is sorted in ascending order 
                if nums[left] <=target and target<nums[mid]: 
                    #target is somewhere in the sorted left half , move right inward 
                    right = mid -1
                else: 
                    #target is not in the left half , so search the right half 
                    left = mid+1
            else: 
                #if left half is not sorted, then the right half is 
                if nums[mid]<target and target<= nums[right]: 
                    #target is somewhere in the sorted right half, move the left pointer inward
                    left = mid +1
                else: 
                    #target is not in right half, so check the left half 
                    right = mid-1
        #target was not found in nums 
        return -1

        