class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        length = len(nums)
        start = 0
        result = []

        for i in range(1, length + 1):

            if i == length or nums[i] != nums[i - 1] + 1:
                end = i - 1

                if start == end:
                    result.append(str(nums[start]))
                else:
                    result.append(f"{nums[start]}->{nums[end]}")

                start = i

        return result