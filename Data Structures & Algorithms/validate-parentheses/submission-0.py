class Solution:
    def isValid(self, s: str) -> bool:
        str_length = len(s)
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}
        if str_length % 2 != 0: return False
        else:
            for char in s:
                if char in mapping:
                    top_element = stack.pop() if stack else '#'
                    if mapping[char] != top_element:
                        return False
                else:
                    stack.append(char)
            return not stack