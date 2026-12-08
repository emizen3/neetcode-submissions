class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i, currList):
            if i == len(nums):
                res.append(currList.copy())
                return 
            currList.append(nums[i])
            dfs(i + 1, currList)
            currList.pop()
            dfs(i + 1, currList)
        
        dfs(0, [])
        return res