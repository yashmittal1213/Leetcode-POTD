class Solution:
    def resultArray(self, nums: list[int], k: int, queries: list[list[int]]) -> list[int]:
        n = len(nums)
        tree_prod = [1] * (4 * n)
        tree_counts = [[0] * k for _ in range(4 * n)]
        
        def merge(l_prod, l_counts, r_prod, r_counts):
            """
            Merges two segment tree nodes (Left and Right).
            Returns (total_product % k, combined_prefix_counts).
            """
            res_prod = (l_prod * r_prod) % k
            res_counts = list(l_counts)
            for r in range(k):
                cnt = r_counts[r]
                if cnt > 0:
                    res_counts[(l_prod * r) % k] += cnt
            return res_prod, res_counts

        def build(node, l, r):
            if l == r:
                rem = nums[l] % k
                tree_prod[node] = rem
                tree_counts[node][rem] = 1
                return
            
            mid = (l + r) // 2
            left, right = 2 * node + 1, 2 * node + 2
            build(left, l, mid)
            build(right, mid + 1, r)
            
            p, c = merge(tree_prod[left], tree_counts[left], tree_prod[right], tree_counts[right])
            tree_prod[node] = p
            tree_counts[node] = c

        def update(node, l, r, idx, val):
            if l == r:
                rem = val % k
                tree_prod[node] = rem
                tree_counts[node] = [0] * k
                tree_counts[node][rem] = 1
                return
            
            mid = (l + r) // 2
            left, right = 2 * node + 1, 2 * node + 2
            if idx <= mid:
                update(left, l, mid, idx, val)
            else:
                update(right, mid + 1, r, idx, val)
                
            p, c = merge(tree_prod[left], tree_counts[left], tree_prod[right], tree_counts[right])
            tree_prod[node] = p
            tree_counts[node] = c

        def query(node, l, r, ql, qr, acc_prod, acc_counts):
            if ql <= l and r <= qr:
                return merge(acc_prod, acc_counts, tree_prod[node], tree_counts[node])
            
            mid = (l + r) // 2
            left, right = 2 * node + 1, 2 * node + 2
            if ql <= mid:
                acc_prod, acc_counts = query(left, l, mid, ql, qr, acc_prod, acc_counts)
            if qr > mid:
                acc_prod, acc_counts = query(right, mid + 1, r, ql, qr, acc_prod, acc_counts)
                
            return acc_prod, acc_counts

        build(0, 0, n - 1)
        ans = []
        
        for idx_i, val_i, start_i, x_i in queries:
            # 1. Update element at index_i
            update(0, 0, n - 1, idx_i, val_i)
            
            # 2. Query valid prefix products modulo k starting at start_i up to n - 1
            init_counts = [0] * k
            _, final_counts = query(0, 0, n - 1, start_i, n - 1, 1 % k, init_counts)
            
            # 3. Append count of prefix products matching remainder x_i
            ans.append(final_counts[x_i])
            
        return ans