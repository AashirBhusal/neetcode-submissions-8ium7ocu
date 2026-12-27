class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictA = {}
        
        


        for i in range(len(nums)):
            answer = target - nums[i]
            
            if answer in dictA:
                return [dictA[answer],i]
            
            dictA[nums[i]] = i

            