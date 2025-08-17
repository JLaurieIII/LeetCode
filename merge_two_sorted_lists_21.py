"""
==============================
LeetCode Problem Journal Entry
==============================

📅 Date: 08-07-2025  
🆔 Problem #: 21  
📌 Problem Name: Merge Two Sorted Lists  
🔗 Problem URL: https://leetcode.com/problems/merge-two-sorted-lists/description/  

---------------------------------
1️⃣ Restate the problem:
---------------------------------
Given two singly linked lists that are individually sorted in non-decreasing order, merge them into a single sorted linked list and return its head.

---------------------------------
2️⃣ Inputs & Outputs:
---------------------------------
Input type & format:
  - Two linked list heads: `list1` and `list2` (type: ListNode or None)
Output type & format:
  - Head node of the merged sorted linked list.

---------------------------------
3️⃣ Edge Cases:
---------------------------------
- Both lists are empty → return None
- One list is empty → return the other list
- Lists with only one node each
- Lists where all values in one are smaller than the other
- Duplicate values across lists

---------------------------------
4️⃣ Data Structures to Use:
---------------------------------
- Linked List nodes (ListNode)
- Use pointers to traverse and build the merged list
- No extra arrays needed (in-place merge)

---------------------------------
5️⃣ Base Case:
---------------------------------
Simplest case:
list1 = None, list2 = None → output = None

---------------------------------
6️⃣ Algorithmic Pattern:
---------------------------------
- Two Pointers (one pointer for each list, moving forward based on comparisons)

---------------------------------
7️⃣ Time & Space Complexity:
---------------------------------
Time complexity: O(n + m) → each node is visited once
Space complexity: O(1) → no extra data structure (excluding the output list)

---------------------------------
8️⃣ Plan:
---------------------------------
1. Create a dummy node to simplify handling the head of the merged list.
2. Maintain a `current` pointer starting at dummy.
3. While both list1 and list2 are not None:
   a. Compare list1.val and list2.val
   b. Append the smaller node to `current.next`
   c. Advance the pointer in that list
   d. Move `current` forward
4. After loop, attach whichever list is not empty to `current.next`
5. Return dummy.next as the head of the merged list.

---------------------------------
9️⃣ Code:
---------------------------------
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode, list2: ListNode) -> ListNode:
        dummy = ListNode()
        current = dummy
        
        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next
        
        # Attach the remaining nodes
        current.next = list1 if list1 else list2
        
        return dummy.next


"""
---------------------------------
🔍 Test Cases:
---------------------------------
Example:
Input: list1 = 1 -> 2 -> 4, list2 = 1 -> 3 -> 4
Output: 1 -> 1 -> 2 -> 3 -> 4 -> 4
Reason: Merge step by step comparing nodes.

"""

# Helper function to build a linked list from Python list
def build_list(values):
    dummy = ListNode()
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next

# Helper function to convert linked list to Python list
def to_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result

# Example manual tests
if __name__ == "__main__":
    sol = Solution()
    l1 = build_list([1, 2, 4])
    l2 = build_list([1, 3, 4])
    merged = sol.mergeTwoLists(l1, l2)
    print(to_list(merged))  # [1, 1, 2, 3, 4, 4]

"""
---------------------------------
📝 Notes & Learnings:
---------------------------------
- Using a dummy node simplifies the pointer handling when building a new list.
- This is a classic "two pointer" linked list problem.
- Remember to handle None inputs first — avoids extra checks later.
---------------------------------
"""
