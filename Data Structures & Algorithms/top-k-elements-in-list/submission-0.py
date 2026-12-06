class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = Counter(nums)
        ans = []
        for tup in freq_dict.most_common(k):
            ans.append(tup[0])
        return ans