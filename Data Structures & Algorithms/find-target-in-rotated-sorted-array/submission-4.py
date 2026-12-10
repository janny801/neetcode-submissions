"""
inputs; 
- list of nums in rotated ascending array with unique elements
- target; integer value to search for in nums 

outputs
- int; index of target in nums 

"""

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums: 
            return -1 
        if len(nums)==1: 
            if nums[0] ==target: 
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
                #left to mid is sorted 
                if nums[left] <= target and target< nums[mid]: 
                    right = mid -1 
                else: 
                    left = mid+1
            else: 
                #mid to right is sorted 
                if nums[mid]<target and target <= nums[right]: 
                    left = mid+1
                else: 
                    right = mid-1
        return -1