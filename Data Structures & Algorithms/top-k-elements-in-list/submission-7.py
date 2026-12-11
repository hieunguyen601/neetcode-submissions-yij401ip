
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        newArray = []
        for item, freq in count.items():
            newArray.append([freq, item])
        
        newArray.sort()
        result = []
        while len(result) < k:
            result.append(newArray.pop()[-1])
        return result