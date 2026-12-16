class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []
        def gen_perm(perm, lo, hi): 
            ans.append(perm[::])
            for i in range(lo, hi): 
                if i > lo and nums[i] == nums[i - 1]:
                    continue
                perm.append(nums[i])
                gen_perm(perm, i + 1, hi)
                perm.pop()
            
        
        gen_perm([], 0, len(nums)) 

        return ans
        




