class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1
        print(right)
        while left < right:
            curent_sum = numbers[left] + numbers[right]
            if curent_sum > target:
                right -= 1
            elif curent_sum < target:
                left += 1
            else:
                return[left + 1, right + 1]
        