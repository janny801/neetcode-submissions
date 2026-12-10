class Solution:
    def findMin(self, nums: List[int]) -> int:
        if not nums: 
            return 0 
        if len(nums)==0:
            return nums[0]

        left = 0
        right = len(nums)-1

        while left<right: 
            mid = left + (right - left) //2
            if nums[mid] > nums[right]: 
                #sorted part with the minimum happens after the midpoint 
                left= mid+1
            else: 
                right = mid
        return nums[left]
        