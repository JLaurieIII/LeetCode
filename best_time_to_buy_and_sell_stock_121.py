"""
==============================
LeetCode Problem Journal Entry
==============================

📅 Date: 08-13-2025 
🆔 Problem #: 121
📌 Problem Name: Best Time to Buy and Sell Stock  
🔗 Problem URL: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description/ 

---------------------------------
1️⃣ Restate the problem:
---------------------------------
We are given a list where each element represents the price of a stock on a given day. We need to determine the maximum profit that can be achieved by choosing exactly one day to buy the stock and a later day to sell it. The buy day must occur before the sell day. If no profit can be made, the result should be 0.

---------------------------------
2️⃣ Inputs & Outputs:
---------------------------------
# Input type & format: prices: List[int] — a list of integers where each element represents the price of a stock on a given day. Length can be from 0 to N.
# Output type & format: the maximum profit that can be achieved (0 if no profit is possible).

---------------------------------
3️⃣ Edge Cases:
---------------------------------
Edge Cases:

1. Empty list → return 0 (no transactions possible).

2. Single price → return 0 (cannot buy and sell on the same day).

3. Prices sorted in descending order → return 0 (no profit possible).

4. All prices identical → return 0 (no profit possible).

5. Duplicates mixed in → should not affect correctness.

6. Very large input size → must still run in O(n) to pass time limits.

7. Buy price must come before sell price — algorithm must enforce order.

---------------------------------
4️⃣ Data Structures to Use:
---------------------------------
Primitive variables (int) to track:

min_price → the lowest price seen so far (buy opportunity).

max_profit → the best profit found so far.

No additional collections (stack, queue, dict) are required since the problem can be solved in O(1) space.

This is an application of a two-pointer / sliding window style approach, even though we only explicitly track the min price and iterate once through the list.

---------------------------------
5️⃣ Base Case:
---------------------------------
# Input: [5]
# Output: 0
# Reason: Cannot sell without buying on a different day.

# Input: [5, 1]
# Output: 0
# Reason: Price decreases, so no profit possible.

# Input: [1, 5]
# Output: 4
# Reason: Buy at 1, sell at 5 → profit 4.

---------------------------------
6️⃣ Algorithmic Pattern:
---------------------------------
# Single-pass scan with tracking (similar to two pointers / sliding window).
# Keep track of the minimum price so far and update the maximum profit 
# whenever the current price - min_price is larger than the recorded max_profit.

---------------------------------
7️⃣ Time & Space Complexity:
---------------------------------
# Time complexity: O(n) — Single scan through the price list.
# Space complexity: O(1) — Only a few variables are used regardless of input size.


---------------------------------
8️⃣ Plan:
---------------------------------
# Step-by-step approach before coding.

---------------------------------
9️⃣ Code:
---------------------------------
"""

class Solution:
    def functionName(self, input_data):
        # Your code here
        pass


"""
---------------------------------
🔍 Test Cases:
---------------------------------
# Example:
# Input: 
# Output: 
# Reason:
"""

# Example manual tests
if __name__ == "__main__":
    sol = Solution()
    print(sol.functionName("test_input"))  # expected_output

"""
---------------------------------
📝 Notes & Learnings:
---------------------------------
# What did you learn from this problem? Any mistakes or optimizations?
---------------------------------
"""
