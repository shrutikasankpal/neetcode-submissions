class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set() # because set stores unique numbers
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False 
