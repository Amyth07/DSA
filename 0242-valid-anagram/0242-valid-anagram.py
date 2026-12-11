class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hsh_s = collections.Counter(s)
        hsh_t = collections.Counter(t)

        for ch in s:
            if ch not in hsh_t or hsh_t[ch] != hsh_s[ch]:
                return False
        return True
