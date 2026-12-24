class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        biggest = nums[0]
        smaller, bigger = 1, 1

        for num in nums:
            new_smaller = min(num * smaller, num * bigger, num)
            new_bigger = max(num * smaller, num * bigger, num)

            smaller, bigger = new_smaller, new_bigger
            biggest = max(biggest, bigger)

        return biggest
