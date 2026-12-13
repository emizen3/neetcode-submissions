class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        si = set()
        res = []
        for i in range(len(nums)):
            if nums[i] in si:
                continue
            target = nums[i]
            #### do two sum here with -target being the target
            j = i + 1
            k = len(nums) - 1
            sj, sk = set(), set()
            while j < k:
                if nums[j] + nums[k] + nums[i] > 0:
                    sk.add(nums[k])
                    while nums[k] in sk and k > 0:
                        k-=1
                elif nums[j] + nums[k] + nums[i] < 0:
                    sj.add(nums[j])
                    while nums[j] in sj and j < len(nums) - 1:
                        j += 1
                    
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    sk.add(nums[k])
                    while nums[k] in sk and k > 0:
                        k-=1
                    sj.add(nums[j])
                    while nums[j] in sj and j < len(nums) - 1:
                        j += 1
            si.add(nums[i])
        return res