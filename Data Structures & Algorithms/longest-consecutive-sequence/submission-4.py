class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        numset = set()
        for num in nums:
            numset.add(num)
        
        longest = 0
        for n in nums:
            if n-1 not in numset:
                length = 0
                while n + length in numset:
                    length += 1
                longest = max(length, longest)
        return longest