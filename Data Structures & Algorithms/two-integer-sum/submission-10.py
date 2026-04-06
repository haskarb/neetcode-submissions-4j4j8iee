class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashmap = {}

        # for i, item in enumerate(nums):
        #     hashmap[item] = i
        
        for i, item in enumerate(nums):
            hashmap[item] = hashmap.get(item, i)
            rem = target-item
            if rem in hashmap and hashmap[rem]!=i:
                return sorted([i, hashmap[rem]])

        