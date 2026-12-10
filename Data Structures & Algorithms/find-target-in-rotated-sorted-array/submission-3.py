"""
inputs 
- list of unique integers to permute

outputs
- all possible orderings of nums in any order


"""

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #edge case 1; empty nums -> no elements can be arranged 
        if not nums: 
            return []
        #edge case 2; 
        if len(nums) ==1: 
            return [[nums[0]]]

        permutations = []
        current = []

        def backtrack() -> None: 
            if len(current) == len(nums): 
                #base case; holds one copy of every number in nums 
                #append list before popping elements
                permutations.append(list(current))
                return 

            for candidate in nums: 
                #skip numbers already in current 
                if candidate in current: 
                    continue
                
                current.append(candidate) 

                backtrack() 
                current.pop()
        backtrack() #start recursion with empty list 
        return permutations 


        