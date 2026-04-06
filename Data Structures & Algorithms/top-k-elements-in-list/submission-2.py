class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq_dict = defaultdict(int)

        for item in nums:
            freq_dict[item] = freq_dict.get(item, 0) + 1

        l = len(nums) 
        buckets = [[] for _ in range(l+1)]

        for it, fre in freq_dict.items():
            buckets[fre].append(it)

        result = []
        for i in range(l, 0, -1):
            if buckets[i]:
                result.extend(buckets[i])
                if len(result) >= k:
                    return result[:k]
        return result

            








        