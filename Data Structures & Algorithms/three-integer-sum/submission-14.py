class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        n_nums = len(nums)

        if n_nums == 3 and sum(nums)==0:
            return [nums]
        res = []

        for i, target in enumerate(nums):
            if i>0 and nums[i-1] == nums[i]:
                continue 

            j = i+1 
            k = n_nums-1
            while j<k:
                current_sum = nums[j] + nums[k] + target

                if current_sum ==0:
                    res.append([nums[i], nums[j], nums[k]])

                    while j < k and nums[j] == nums[j+1]:
                        j += 1
                    while j < k and nums[k] == nums[k-1]:
                        k -= 1
                    j+=1
                    k-=1
                    
                elif current_sum<0:
                    j+=1
                elif current_sum > 0:
                    k-=1
                
        return res


                









        