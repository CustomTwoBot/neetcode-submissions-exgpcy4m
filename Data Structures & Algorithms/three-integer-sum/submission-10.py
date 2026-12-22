class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        i = 0
        res = []

        for i in range(len(nums)):
            leftPtr = i + 1
            rightPtr = len(nums) - 1
            while leftPtr < rightPtr:
                sum = nums[leftPtr] + nums[rightPtr] + nums[i]
                if sum > 0:
                    rightPtr -= 1
                elif sum < 0:
                    leftPtr += 1
                else:
                    group = [nums[leftPtr], nums[i], nums[rightPtr]]
                    if group not in res:
                        res.append(group)
                    leftPtr += 1
                    rightPtr -= 1
                
            

        
        return res


