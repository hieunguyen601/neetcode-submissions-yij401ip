class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        window_counter = Counter()
        start = 0
        result = 0
        for end in range(len(s)):
            window_counter[s[end]] += 1
            while (end - start + 1) - max(window_counter.values()) > k:
                window_counter[s[start]] -= 1
                start += 1

            result = max(result, end - start + 1)
        return result