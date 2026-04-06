class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freqdict = defaultdict(int)

        for n in nums:
            freqdict[n] = freqdict.get(n, 0) + 1

        # print(sorted((freqdict.values())))
        freqs  = freqdict.values()
        topkfreqs = sorted(freqs)[-k:]

        # return topkfreqs
        # print(topkfreqs)
        res = []
        for k, v in freqdict.items():
            if v in topkfreqs:
                res.append(k)
            
        return res
        