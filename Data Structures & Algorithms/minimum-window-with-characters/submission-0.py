class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""
        
        counts_t = Counter(t)
        need = len(counts_t)
        have = 0

        left = 0
        res = [-1, -1]
        res_len = float('inf')

        window_count = defaultdict(lambda: 0)
        for right in range(len(s)):
            c = s[right]
            window_count[c] += 1

            if c in counts_t and window_count[c] == counts_t[c]:
                have += 1
            
            while have == need:
                if (right - left + 1) <= res_len:
                    res = [left, right]
                    res_len = right - left + 1

                window_count[s[left]] -= 1
                if s[left] in counts_t and window_count[s[left]] < counts_t[s[left]]:
                    have -= 1
                left += 1
        left, right = res
        if res_len != float('inf'):
            return s[left : right + 1]
        return ""
