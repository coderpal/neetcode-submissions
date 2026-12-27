class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # create an empty set, for lookup later
        seen = set()

        # traverse through the loop
        # step 1: traverse through the list 'nums'
        # step 2: see if the number in the list is there in the set
        # step 3: if not, then add the number in the set
        # loop again, if while traversing, the number is in set, then contains duplicate
        # if set remains empty, it does not contain duplicates
        for num in nums:
            if num in seen:
                return True
            seen.add(num)  #seen.add() should be out of if loop, otherwise it wont be added
        return False