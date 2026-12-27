class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters_s = sorted(list(s))
        letters_t = sorted(list(t))
        if letters_s == letters_t:
            return True

        return False

        