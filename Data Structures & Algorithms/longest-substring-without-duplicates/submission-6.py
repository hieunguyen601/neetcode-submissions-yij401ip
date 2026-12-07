class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window_counter = Counter()
        left = 0
        count = 0

        for right in range(len(s)):
            leading_char = s[right]
            window_counter[leading_char] += 1
            while window_counter[leading_char] > 1:
                removing_char = s[left]
                window_counter[removing_char] -= 1
                left += 1
            count = max(count, right - left + 1)
        return count    
        