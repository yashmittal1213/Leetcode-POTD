from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group = m
        item_group = [0] * n
        for i, g in enumerate(group):
            if g == -1:
                item_group[i] = next_group
                next_group += 1
            else:
                item_group[i] = g

        total_groups = next_group

        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indeg = [0] * n

        group_adj: list[set[int]] = [set() for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for curr, prevs in enumerate(beforeItems):
            g_curr = item_group[curr]
            for prev in prevs:
                item_adj[prev].append(curr)
                item_indeg[curr] += 1

                g_prev = item_group[prev]
                if g_prev != g_curr and g_curr not in group_adj[g_prev]:
                    group_adj[g_prev].add(g_curr)
                    group_indeg[g_curr] += 1

        def topo_sort(
            num_nodes: int, adj: list[list[int]] | list[set[int]], indeg: list[int]
        ) -> list[int]:
            q: deque[int] = deque(i for i in range(num_nodes) if indeg[i] == 0)
            order: list[int] = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == num_nodes else []

        item_order = topo_sort(n, item_adj, item_indeg)
        if not item_order:
            return []

        group_order = topo_sort(total_groups, group_adj, group_indeg)
        if not group_order:
            return []

        grouped_items: dict[int, list[int]] = defaultdict(list)
        for item in item_order:
            grouped_items[item_group[item]].append(item)

        result: list[int] = []
        for g in group_order:
            result.extend(grouped_items[g])

        return result