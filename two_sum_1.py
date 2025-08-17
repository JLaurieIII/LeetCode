"""
==============================
LeetCode Problem Journal Entry
==============================

📅 Date: 08-06-2025
🆔 Problem #: 1
📌 Problem Name: TwoSum  
🔗 Problem URL: https://leetcode.com/problems/two-sum/description/

---------------------------------
1️⃣ Restate the problem:
---------------------------------
When given a list of numbers and a target number, find the indices of the two numbers that sum to the target number.

Given a list of integers nums and an integer target, return the indices of the two numbers such that they add up to target.  
You may assume each input has exactly one solution, and you may not use the same element twice.  
You can return the answer in any order.

---------------------------------
2️⃣ Inputs & Outputs:
---------------------------------
Input type & format: nums: List[int], target: int  
Output type & format: List[int]

---------------------------------
3️⃣ Edge Cases:
---------------------------------
- Empty list: nums = [], target = 5 → return []
- List with one number: nums = [5], target = 5 → return []
- Same number twice: nums = [3, 3], target = 6 → return [0, 1]
- Negative numbers: nums = [-1, -2, -3, -4], target = -6
- Multiple valid pairs: nums = [1, 2, 3, 4], target = 5
- Large numbers: nums = [10**9, 3, 2], target = 10**9 + 2

---------------------------------
4️⃣ Data Structures to Use:
---------------------------------
Dictionary (hash map) → for O(1) lookups.

---------------------------------
5️⃣ Base Case:
---------------------------------
nums = [2, 7], target = 9 → Output: [0, 1]

---------------------------------
6️⃣ Algorithmic Pattern:
---------------------------------
Hash Map Lookup Pattern

---------------------------------
7️⃣ Time & Space Complexity:
---------------------------------
Time complexity: O(n) → single pass  
Space complexity: O(n) → store elements in dictionary

---------------------------------
8️⃣ Plan:
---------------------------------
1. Create an empty dictionary `seen` to store number → index mapping.
2. Iterate through nums with index:
   - Calculate complement = target - num
   - If complement exists in seen: return [seen[complement], current_index]
   - Else store num in seen.
3. Return [] if no match (not expected per constraints).

---------------------------------
9️⃣ Code:
---------------------------------
"""

class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        return []


"""
---------------------------------
🔍 Test Cases:
---------------------------------
# Input: [2,7,11,15], target = 9
# Output: [0,1]
# Reason: nums[0] + nums[1] = 2 + 7 = 9

# Input: [3,2,4], target = 6
# Output: [1,2]
# Reason: nums[1] + nums[2] = 2 + 4 = 6

# Input: [3,3], target = 6
# Output: [0,1]
# Reason: nums[0] + nums[1] = 3 + 3 = 6
"""

# Example manual tests
if __name__ == "__main__":
    sol = Solution()
    print(sol.twoSum([2,7,11,15], 9))  # [0,1]
    print(sol.twoSum([3,2,4], 6))      # [1,2]
    print(sol.twoSum([3,3], 6))        # [0,1]

"""
---------------------------------
📝 Notes & Learnings:
---------------------------------
- Learned that using a hash map eliminates the need for nested loops (O(n^2) → O(n)).
- Order of returned indices does not matter.
- Must check for complement *before* storing the current number to avoid using the same index twice.
---------------------------------
"""
