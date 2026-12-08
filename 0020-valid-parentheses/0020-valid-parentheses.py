class Solution:
    def isValid(self, s: str) -> bool:
        seen = {')': '(', '}': '{', ']': '['}
        stack = []
        for ch in s:
            if stack and stack[-1] == seen.get(ch):
                stack.pop()
            else:
                stack.append(ch)
        
        return True if not stack else False


