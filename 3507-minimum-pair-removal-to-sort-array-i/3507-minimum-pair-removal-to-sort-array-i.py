class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        count = 0

        while nums != sorted(nums):
            min_sum = float('inf')
            index = 0

            for i in range(len(nums) - 1):
                current_sum = nums[i] + nums[i + 1]

                if current_sum < min_sum:
                    min_sum = current_sum
                    index = i

            nums[index] = min_sum
            nums.pop(index + 1)

            count += 1

        return count