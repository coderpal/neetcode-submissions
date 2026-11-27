class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # Create empty hash set, to store unique values
        seen = set()

        # iterate over nums, add numbers to set, and check if any value is there
        for i in nums:

            # check if the value is in hash set
            if i in seen:
                
                # return True, if duplicates
                return True
            
            # add value to the hash set
            seen.add(i)
        
        # return False, if no duplicates
        return False


            

        