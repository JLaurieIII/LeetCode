"""
==============================
LeetCode Problem Journal Entry
==============================

📅 Date: 08-09-2025  
🆔 Problem #: 20 
📌 Problem Name: Valid Parentheses 
🔗 Problem URL: https://leetcode.com/problems/valid-parentheses/description/ 

---------------------------------
1️⃣ Restate the problem:
---------------------------------
Verify that the string of a combination of parenthesis, brackets, and curly brackets are valid in that there is a closing bracket for each opener and in the order necessary for them to be valid.

---------------------------------
2️⃣ Inputs & Outputs:
---------------------------------
Input type & format: string s
Output type & format: Boolean (True if valid and False if invalid)

---------------------------------
3️⃣ Edge Cases:
---------------------------------
- Empty String: True
- Single Character: False
- Odd Length String: False
- Mismatched Types: False
- Proper Nesting: True (if proper)

---------------------------------
4️⃣ Data Structures to Use:
---------------------------------
Stack (list in python)

---------------------------------
5️⃣ Base Case:
---------------------------------
Empty string and should return True immediately

---------------------------------
6️⃣ Algorithmic Pattern:
---------------------------------
Stack-based matching (classic parsing problem)

---------------------------------
7️⃣ Time & Space Complexity:
---------------------------------
Time complexity: O(n) - need to scan the string once.
Space complexity: O(n) - in worst case, all characters are opening brackets 

---------------------------------
8️⃣ Plan:
---------------------------------
1. Create a mapping from closing brackets to opening brackets.
2. Initialize an empty stack.
3. Iterate through each character in the string:
    - If it's an opening bracket, push to stack.
    - If it's a closing bracket:
        - Check if stack is not empty and top of stack matches mapping.
        - If mismatch or empty, return False.
4. At the end, return True if stack is empty (all matched), else False.

---------------------------------
9️⃣ Code:
---------------------------------
"""

class Solution(object):
    def isValid(self, s):
        if len(s) % 2 != 0:
            return False  # odd length can't be valid
        
        mapping = {')': '(', '}': '{', ']': '['}
        stack = []
        
        for char in s:
            if char in '({[':  # direct check, no dict lookup
                stack.append(char)
            else:
                if not stack or stack[-1] != mapping[char]:
                    return False
                stack.pop()
        
        return not stack         
        

"""
---------------------------------
🔍 Test Cases:
---------------------------------

"""

if __name__ == "__main__":
    sol = Solution()
    print(sol.isValid("()"))        # True
    print(sol.isValid("()[]{}"))    # True
    print(sol.isValid("(]"))        # False
    print(sol.isValid("([)]"))      # False
    print(sol.isValid("{[]}"))      # True
    print(sol.isValid(""))          # True
    print(sol.isValid("("))         # False

"""
---------------------------------
📝 Notes & Learnings:
---------------------------------
# What did you learn from this problem? Any mistakes or optimizations?
---------------------------------

- Remembered that a stack is perfect for LIFO situations like nested parentheses.
- Learned to use a mapping dictionary to easily check matching pairs.
- Important to check both "stack is not empty" and "top matches".
- Ending condition is that the stack must be empty for the string to be valid.

"""
