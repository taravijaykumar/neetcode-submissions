class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # [10,20,20,30,30,30].    2
        count = {}  # { 10 : 1, 20: 2, 30: 3}
        freq = [[] for i in range(len(nums) + 1)] # [ [] [10,] [20,] [30,] [] []]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        for num, cnt in count.items():
            freq[cnt].append(num)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
