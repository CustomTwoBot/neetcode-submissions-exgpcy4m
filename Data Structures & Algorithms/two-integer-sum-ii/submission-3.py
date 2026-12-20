class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        leftPtr = 0
        rightPtr = len(numbers) - 1

        while leftPtr < rightPtr:
            sum = numbers[leftPtr] + numbers[rightPtr]

            if sum < target:
                leftPtr += 1
            elif sum > target:
                rightPtr -= 1
            else:
                return [leftPtr + 1, rightPtr + 1]
