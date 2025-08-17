"""
==============================
LeetCode Problem Journal Entry
==============================

📅 Date: 08-10-2025  
🆔 Problem #: 53  
📌 Problem Name: Maximum Subarray 
🔗 Problem URL: https://leetcode.com/problems/maximum-subarray/description/  

---------------------------------
1️⃣ Restate the problem:
---------------------------------
Given an integer array `nums`, find the contiguous subarray (containing at least one number) 
that has the largest sum and return its sum.

---------------------------------
2️⃣ Inputs & Outputs:
---------------------------------
# Input type & format:
- A list of integers, e.g. [-2, 1, -3, 4, -1, 2, 1, -5, 4]

# Output type & format:
- An integer representing the maximum sum of any contiguous subarray.

---------------------------------
3️⃣ Edge Cases:
---------------------------------
- Array has only one element.
- All numbers are negative.
- All numbers are positive.
- Mixed positive and negative numbers.
- Very large arrays.

---------------------------------
4️⃣ Data Structures to Use:
---------------------------------
- Simple integer variables to track current sum and max sum.
- No need for advanced structures.

---------------------------------
5️⃣ Base Case:
---------------------------------
- Single element array: return that element.
Example: [5] → 5

---------------------------------
6️⃣ Algorithmic Pattern:
---------------------------------
- Kadane's Algorithm (Dynamic Programming approach).

---------------------------------
7️⃣ Time & Space Complexity:
---------------------------------
# Time complexity:  O(n) — one pass through the array.
# Space complexity: O(1) — only a few variables used.

---------------------------------
8️⃣ Plan:
---------------------------------
1. Initialize `current_sum` and `max_sum` with the first element of the array.
2. Iterate from the second element to the end:
   - Update `current_sum` as the maximum of the current number or current_sum + current number.
   - Update `max_sum` as the maximum of max_sum and current_sum.
3. Return `max_sum`.

---------------------------------
9️⃣ Code:
---------------------------------
"""

class Solution:
    def maxSubArray(self, nums):
        current_sum = nums[0]
        max_sum = nums[0]
        
        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)
        
        return max_sum


"""
---------------------------------
🔍 Test Cases:
---------------------------------
# Example:
# Input: [-2,1,-3,4,-1,2,1,-5,4]
# Output: 6
# Reason: [4, -1, 2, 1] has the largest sum = 6

# Input: [1]
# Output: 1
# Reason: Only one element.

# Input: [5,4,-1,7,8]
# Output: 23
# Reason: Entire array sum.

"""

# Example manual tests
if __name__ == "__main__":
    sol = Solution()
    print(sol.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))  # 6
    print(sol.maxSubArray([1]))  # 1
    print(sol.maxSubArray([5,4,-1,7,8]))  # 23

"""
---------------------------------
📝 Notes & Learnings:
---------------------------------
- Learned Kadane's Algorithm: reset the current sum when it becomes less than the current number.
- Always track the global max.
- Simple yet very powerful for contiguous subarray problems.
---------------------------------
"""
