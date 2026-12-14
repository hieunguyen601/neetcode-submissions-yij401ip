class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = defaultdict(list)
        for element in strs:
            sortedElement = sorted(element)
            result["".join(sortedElement)].append(element)
        return list(result.values())