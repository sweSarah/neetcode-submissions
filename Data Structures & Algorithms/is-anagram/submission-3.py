class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(list(s)) != len(list(t)): return False
        else:
            return Counter(s) == Counter(t)