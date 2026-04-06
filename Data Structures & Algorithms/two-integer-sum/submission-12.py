class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hashmap = {}
        for i, item in enumerate(nums):
            rem = target-item
            if rem in hashmap:
                return [hashmap[rem], i]
            hashmap[item] = i

        