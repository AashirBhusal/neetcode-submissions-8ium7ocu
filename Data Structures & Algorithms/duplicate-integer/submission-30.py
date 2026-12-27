class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dictA = {}

        for i in range(len(nums)):
            if nums[i] in dictA:
                return True
            else:
                dictA[nums[i]] = i
                

        return False
