# inputs; 
#     - nums; list of unique integers to permute 

# outputs; 
#     - List[List[int]] ; all possible orderings(permutations) of nums in any order

from typing import List
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        #edge case 1; input list is empty then no elements can be arranged -> return an empty list 
        if not nums: 
            return []
        
        #edge case 2; single element list only has one possible permutation 
        if len(nums) ==1: 
            return [[nums[0]]]

        permutations = [] #store every completed permutation once its length reaches len(nums) 

        current = [] #track unique numbers along the active recursion path 

        def backtrack() -> None: 
            #base case: current holds one copy of every number in nums -> append a fresh list copy before popping elements on return 
            if len(current) == len(nums): 
                permutations.append(list(current))
                return 

            #advance across each candidate number in nums 
            for candidate in nums: 
                #skip numbers already present in current so each number only appears once 
                if candidate in current: 
                    continue
                
                #choose candidate for the next slot in current
                current.append(candidate) 

                #recurse deeper to fill remaining slots 
                backtrack()

                #remove candidate so other recursion branches can try it next 
                current.pop()
        #start recursion with an empty list 
        backtrack()
        return permutations

        


        