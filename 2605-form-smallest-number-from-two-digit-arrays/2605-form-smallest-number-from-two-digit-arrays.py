class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        min1 = min(nums1)
        min2 = min(nums2)

        common = 10

        for num1 in nums1:
            for num2 in nums2:
                if num1 == num2:
                    common = min(common, num1)

        if common != 10:
            return common
        elif min1 > min2:
            return (min2 * 10) + min1
        else:
            return (min1 * 10) + min2