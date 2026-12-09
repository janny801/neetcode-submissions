from typing import List
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        #edge case 1; nums is empty or target is nonpositive (then there is no valid combination that exists)
        if not nums or target<=0: 
            return []
        
        #store all valid combinations that sum to target
        combinations =[]

        #track the current sequence of chosen numbers along the active recursion branch 
        current = []


        #"-> None": backtrack helper function doesnt return a useful value (updates the outer combinations and current lists directly) 
        def backtrack(startIndex: int, currentSum: int) -> None: 
            #base case 1: current path reached exact target sum -> record a copy 
            if currentSum == target: 
                combinations.append(list(current))
                return 
            
            #base case 2: current sum is greater than target -> prune this branch 
            if currentSum> target: 
                return 
            
            #explore candidates starting from startIndex so that we can reuse nums[index]
            # avoid using duplicate combinations in different orders
            for index in range(startIndex, len(nums)): 
                candidateValue = nums[index]

                #choose candidateValue and add it to the active combination 
                current.append(candidateValue)

                #reuse index so we can pick nums[index] again on the next step 
                backtrack(index, currentSum + candidateValue)

                #undo the current choice(backtrack) before trying the next candidate
                current.pop()
        
        #start recursion at index 0 with a running sum of 0 
        backtrack(0,0)
        return combinations

        