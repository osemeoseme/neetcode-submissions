class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ordered_nums = sorted(nums)

        for i in range(len(ordered_nums) - 1):
            if ordered_nums[i] == ordered_nums[i+1]:
                return True

        return False