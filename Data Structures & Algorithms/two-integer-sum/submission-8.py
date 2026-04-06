class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashmap = {}

        for i, item in enumerate(nums):
            hashmap[item] = i
        
        for i, item in enumerate(nums):
            j = hashmap.get(target-item, 0)
            if i!=j and nums[i] + nums[j] == target:
                return [i, j]


        