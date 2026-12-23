class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        # we will use Kadanes Algorithm

        # initialize current_sum and max_sum from 0th Index
        current_sum = nums[0]
        max_sum = nums[0]

        # traverse through the list
        # find running total
        # extend running total
        # add to max unless non-negative
        for num in nums[1:]: # start from index 1

            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)

        return max_sum