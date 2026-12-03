class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)
        pairs = count.most_common(k)
        return [n for n, f in pairs]


