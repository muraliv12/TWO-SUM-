from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] +nums[j] == target:
                    return[i,j]
                

"""
Problem: Two Sum
Difficulty: Easy

Approach:
- Use two nested loops.
- Compare each element with every remaining element.
- Return indices when the target sum is found.

Time Complexity: O(n²)
Space Complexity: O(1)
"""