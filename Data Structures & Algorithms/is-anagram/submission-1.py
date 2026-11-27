class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # this is a FREQUENCY MAP question

        # first check the length of each strings
        # if length is not equal, then they cannot be anagram
        if len(s) != len(t):
            return False

        # create empty dictionary to store frequency maps
        count_s = {}
        count_t = {}

        # iterate over both the strings
        # use .get()
        for i in range(len(s)):    # since both the len(s) & len(t) are same

            # map the frequencies in the resp. empty dicts
            count_s[s[i]] = count_s.get(s[i], 0) + 1
            count_t[t[i]] = count_t.get(t[i], 0) + 1

        # return bool value, after checking if both the 
        # frequency maps are equal
        return count_s == count_t


        