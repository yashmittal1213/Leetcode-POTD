# Precompute minimal digits required to obtain at least c2 twos and c3 threes
DP = [[0] * 40 for _ in range(60)]
for i in range(60):
    for j in range(40):
        if i == 0 and j == 0: 
            continue
        res = float('inf')
        if i > 0: res = min(res, 1 + DP[max(0, i - 1)][j])                 # use '2'
        if j > 0: res = min(res, 1 + DP[i][max(0, j - 1)])                 # use '3'
        if i > 0: res = min(res, 1 + DP[max(0, i - 2)][j])                 # use '4'
        if i > 0 or j > 0: res = min(res, 1 + DP[max(0, i - 1)][max(0, j - 1)])  # use '6'
        if i > 0: res = min(res, 1 + DP[max(0, i - 3)][j])                 # use '8'
        if j > 0: res = min(res, 1 + DP[i][max(0, j - 2)])                 # use '9'
        DP[i][j] = res

def get_digit_factors(d: int):
    if d == 1: return (0, 0, 0, 0)
    if d == 2: return (1, 0, 0, 0)
    if d == 3: return (0, 1, 0, 0)
    if d == 4: return (2, 0, 0, 0)
    if d == 5: return (0, 0, 1, 0)
    if d == 6: return (1, 1, 0, 0)
    if d == 7: return (0, 0, 0, 1)
    if d == 8: return (3, 0, 0, 0)
    if d == 9: return (0, 2, 0, 0)
    return (0, 0, 0, 0)

class Solution:
    def smallestNumber(self, num: str, t: int) -> str:
        # Extract prime factors from t
        tc2 = tc3 = tc5 = tc7 = 0
        while t % 2 == 0: tc2 += 1; t //= 2
        while t % 3 == 0: tc3 += 1; t //= 3
        while t % 5 == 0: tc5 += 1; t //= 5
        while t % 7 == 0: tc7 += 1; t //= 7
        
        # If t has any other prime factors, it's impossible to form with digits 1-9
        if t > 1:
            return "-1"
            
        n = len(num)
        
        # Determine the first zero's index. A zero-free number cannot share a prefix ending at or past a '0'
        first_zero = n
        for i in range(n):
            if num[i] == '0':
                first_zero = i
                break
                
        # Precompute the prefix prime factors of `num`
        pref_c2, pref_c3, pref_c5, pref_c7 = [0]*(n+1), [0]*(n+1), [0]*(n+1), [0]*(n+1)
        for i in range(n):
            if num[i] == '0': break
            d_c2, d_c3, d_c5, d_c7 = get_digit_factors(int(num[i]))
            pref_c2[i+1] = pref_c2[i] + d_c2
            pref_c3[i+1] = pref_c3[i] + d_c3
            pref_c5[i+1] = pref_c5[i] + d_c5
            pref_c7[i+1] = pref_c7[i] + d_c7
            
        best_k = -1
        best_d = -1
        
        # Phase 1: Try to keep the longest valid prefix
        for k in range(min(n, first_zero), -1, -1):
            req_c2 = max(0, tc2 - pref_c2[k])
            req_c3 = max(0, tc3 - pref_c3[k])
            req_c5 = max(0, tc5 - pref_c5[k])
            req_c7 = max(0, tc7 - pref_c7[k])
            
            # Check if the exact number `num` itself satisfies all requirements
            if k == n:
                if req_c2 == 0 and req_c3 == 0 and req_c5 == 0 and req_c7 == 0:
                    return num
                continue
                
            start_d = int(num[k]) + 1
            for d in range(start_d, 10):
                d_c2, d_c3, d_c5, d_c7 = get_digit_factors(d)
                rem_c2 = max(0, req_c2 - d_c2)
                rem_c3 = max(0, req_c3 - d_c3)
                rem_c5 = max(0, req_c5 - d_c5)
                rem_c7 = max(0, req_c7 - d_c7)
                
                rem_len = n - 1 - k
                if rem_c5 + rem_c7 + DP[rem_c2][rem_c3] <= rem_len:
                    best_k = k
                    best_d = d
                    break
                    
            if best_k != -1:
                break
                
        # Phase 2: Build the resulting suffix
        ans = []
        if best_k != -1:
            # We found a valid prefix of length best_k
            ans.extend(list(num[:best_k]))
            ans.append(str(best_d))
            req_c2 = max(0, tc2 - pref_c2[best_k] - get_digit_factors(best_d)[0])
            req_c3 = max(0, tc3 - pref_c3[best_k] - get_digit_factors(best_d)[1])
            req_c5 = max(0, tc5 - pref_c5[best_k] - get_digit_factors(best_d)[2])
            req_c7 = max(0, tc7 - pref_c7[best_k] - get_digit_factors(best_d)[3])
            rem_len = n - 1 - best_k
        else:
            # No prefix works, expand the number length
            rem_len = max(n + 1, tc5 + tc7 + DP[tc2][tc3])
            req_c2, req_c3, req_c5, req_c7 = tc2, tc3, tc5, tc7
            
        # Greedily pick the smallest valid digit from left to right
        for _ in range(rem_len):
            for d in range(1, 10):
                d_c2, d_c3, d_c5, d_c7 = get_digit_factors(d)
                n_c2 = max(0, req_c2 - d_c2)
                n_c3 = max(0, req_c3 - d_c3)
                n_c5 = max(0, req_c5 - d_c5)
                n_c7 = max(0, req_c7 - d_c7)
                
                if n_c5 + n_c7 + DP[n_c2][n_c3] <= rem_len - 1:
                    ans.append(str(d))
                    req_c2, req_c3, req_c5, req_c7 = n_c2, n_c3, n_c5, n_c7
                    rem_len -= 1
                    break
                    
        return "".join(ans)
        