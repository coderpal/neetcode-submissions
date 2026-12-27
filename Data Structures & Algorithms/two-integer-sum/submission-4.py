class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # we will use hashmap here
        seen = {}   # initialize an empty dictionary

        # traverse through the list
        for index, num in enumerate(nums):  # enumerate gives the index & the element

            complement = target - num   # we will use the basic math to find the complement

            if complement in seen:

                return [seen[complement], index]    # return the index of complement, and the index

            seen[num] = index   # record current number and its index in dictionary

        return []


        