class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # pref[k]: earliest index in t where s[:k] finishes matching as a subsequence
        pref = [m] * (n + 1)
        pref[0] = -1
        j = 0
        for k in range(1, n + 1):
            ch = s[k - 1]
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            pref[k] = j
            j += 1

        # If full string s already matches t, no replacement is needed
        if pref[n] < m:
            return True

        # suff[k]: latest index in t where s[k:] starts matching as a subsequence
        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for k in range(n - 1, -1, -1):
            ch = s[k]
            while j >= 0 and t[j] != ch:
                j -= 1
            if j < 0:
                break
            suff[k] = j
            j -= 1

        # Try replacing s[i]: s[:i] ends at pref[i], s[i+1:] starts at suff[i+1].
        # Need at least one character in t strictly between pref[i] and suff[i+1],
        # i.e., pref[i] + 1 < suff[i + 1] - 1  <=>  pref[i] + 2 <= suff[i + 1].
        for i in range(n):
            if pref[i] < m and suff[i + 1] != -1:
                if pref[i] + 2 <= suff[i + 1]:
                    return True

        return False