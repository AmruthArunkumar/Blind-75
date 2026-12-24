class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        longest = 0
        for num in numset:
            if num - 1 not in numset:
                currlen = 1
                currnum = num + 1
                while currnum in numset:
                    currlen += 1
                    currnum += 1
                longest = max(currlen, longest)
        return longest