class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # here, we will see if both the string has same length
        # to be an anagram, both of them should have same characters
        if len(s) != len(t):
            return False

        # initialize empty hashmap (dictionary)
        # we will use frequency map technique
        char_s = {}
        char_t = {}

        # traverse through both the strings
        # check if both of them has exact count of 
        # we will use get method

        for ch in s:
            char_s[ch] = char_s.get(ch, 0) + 1

        for ch in t:
            char_t[ch] = char_t.get(ch, 0) + 1

        return char_s == char_t
        