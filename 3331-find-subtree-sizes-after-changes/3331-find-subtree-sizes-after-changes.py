
class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        children = [[] for _ in range(n)]

        for i in range(1, n):
            children[parent[i]].append(i)

        last = [-1] * 26
        prev = [-1] * n
        new_parent = parent[:]

        stack = [(0, 0)]

        while stack:
            node, state = stack.pop()
            c = ord(s[node]) - ord('a')

            if state == 0:
                prev[node] = last[c]

                if last[c] != -1:
                    new_parent[node] = last[c]

                last[c] = node

                stack.append((node, 1))

                for child in children[node]:
                    stack.append((child, 0))
            else:
                last[c] = prev[node]

        new_children = [[] for _ in range(n)]

        for i in range(1, n):
            new_children[new_parent[i]].append(i)

        order = [0]
        for node in order:
            order.extend(new_children[node])

        ans = [1] * n

        for node in reversed(order):
            for child in new_children[node]:
                ans[node] += ans[child]

        return ans
