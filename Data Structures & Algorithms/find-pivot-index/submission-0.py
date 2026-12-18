class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix_sum = 0
        total_sum = sum(nums)

        for i in range(len(nums)):
            suffix_sum = total_sum - prefix_sum - nums[i]

            if prefix_sum == suffix_sum:
                return i
            
            prefix_sum += nums[i]
        
        return -1