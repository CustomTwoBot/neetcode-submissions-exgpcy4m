class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        count = 0
        maxCount = 0
        i = 1

        for i in range(len(nums)):
            if i == 0 or nums[i] - nums[i - 1] == 1:
                count += 1
                maxCount = max(maxCount, count)
            elif nums[i] - nums[i - 1] > 1:
                count = 1

            i += 1
        
        return maxCount