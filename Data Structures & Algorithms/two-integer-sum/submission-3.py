class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # create an empty hashmap
        # used to store values and its index as per iteration
        seen = {}

        # iterate using for loop
        # enumerate helps us to save index as well
        for i, n in enumerate(nums):

            # we'll find complement
            # time complexity is O(N)
            # Brute force iterates individually, O(N^2)
            complement = target - n

            # check if complement is in seen
            # if available, return the list consisting of
            # index of complement, and index i of n
            if complement in seen:
                return [seen[complement], i]

            # if complement not in see
            # add the n and its index in hashmap
            seen[n] = i

        # finally, return the list
        return []
                