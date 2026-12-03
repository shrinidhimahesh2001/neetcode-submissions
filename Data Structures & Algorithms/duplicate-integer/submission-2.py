from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        deup = Counter(nums)
        if any(x>1 for x in deup.values()):
            return True
        return False
        