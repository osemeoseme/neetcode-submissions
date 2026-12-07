class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevValue = {}
        
        for i, v in enumerate(nums):
            diff = target - v

            if diff in prevValue:
                return [prevValue[diff], i]

            prevValue[v] = i

        return []
        