class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        letters_s = {}
        letters_t = {}

        for letter in s:
            letters_s[letter] = letters_s.get(letter, 1) + 1

        for letter in t:
            letters_t[letter] = letters_t.get(letter, 1) + 1

        if letters_s.items() == letters_t.items():
            return True

        return False