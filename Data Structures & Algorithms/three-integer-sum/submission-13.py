class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        si = set()
        for i in range(len(nums)):
            if nums[i] in si:
                continue
            j = i + 1
            k = len(nums) - 1
            sk = set()
            sj = set()
            while j < k and j < len(nums) and k > -1:
                if nums[i] + nums[j] + nums[k] > 0:
                    sk.add(nums[k])
                    while nums[k] in sk and k > -1:
                        k -= 1
                    
                elif nums[i] + nums[j] + nums[k] < 0:
                    sj.add(nums[j])
                    while nums[j] in sj and j < len(nums) - 1:
                        j += 1
                    
                else:
                    sj.add(nums[j])
                    res.append([nums[i], nums[j], nums[k]])
                    while nums[j] in sj and j < len(nums) - 1:
                        j += 1
            si.add(nums[i])
        return res