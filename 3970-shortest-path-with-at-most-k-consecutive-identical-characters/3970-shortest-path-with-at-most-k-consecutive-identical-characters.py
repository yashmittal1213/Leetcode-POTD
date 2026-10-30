import heapq
from typing import List

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], labels: str, k: int) -> int:
        # Build adjacency list: u -> list of (v, w)
        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))
            
        start_char = ord(labels[0]) - ord('a')
        
        # Priority queue stores (distance, u, char_id, count)
        # State tracking: (u, current_character_id, consecutive_count)
        dist = {(0, start_char, 1): 0}
        pq = [(0, 0, start_char, 1)]
        
        while pq:
            d, u, char_id, count = heapq.heappop(pq)
            
            if d > dist.get((u, char_id, count), float('inf')):
                continue
                
            # If we reach the destination node, return the accumulated weight
            if u == n - 1:
                return d
                
            for v, w in adj[u]:
                v_char = ord(labels[v]) - ord('a')
                
                if v_char == char_id:
                    new_count = count + 1
                    if new_count > k:
                        continue
                    new_char_id = char_id
                else:
                    new_count = 1
                    new_char_id = v_char
                    
                next_state = (v, new_char_id, new_count)
                new_dist = d + w
                
                if new_dist < dist.get(next_state, float('inf')):
                    dist[next_state] = new_dist
                    heapq.heappush(pq, (new_dist, v, new_char_id, new_count))
                    
        return -1