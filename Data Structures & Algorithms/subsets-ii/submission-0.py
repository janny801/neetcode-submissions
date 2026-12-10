"""
inputs; 
- integer array that may contain duplicate values 

outputs; 
- unique subsets of nums in any order without duplicates 

"""

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        #edge case 1; empty array only has one subset (empty subset) 
        if not nums: 
            return [[]]

        #edge case 2; single element array produces empty subset and that element 
        if len(nums) ==1: 
            return [[], [nums[0]]]

        sortednums = sorted(nums) 

        subsets = [] #store every unique subset collected during backtracking 
        current = [] #elements chosen on the current recusion path 
        def backtrack (startIndex: int) -> None: 
            subsets.append(list(current))

            for i in range(startIndex, len(sortednums)): 
                #skip duplicate vlaues so we dont have duplicate subsets from adjacent equal element s
                if i> startIndex and sortednums[i] == sortednums[i-1]: 
                    continue
                
                current.append(sortednums[i])

                #recurse with i+1 so each element in sortednums is used at most once per subset path 
                backtrack(i+1)

                current.pop()
        backtrack(0) #begin recursion from index 0 with an empty current subset
        return subsets
        