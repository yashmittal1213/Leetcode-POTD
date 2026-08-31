# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        # A list with fewer than 3 nodes cannot have any critical points
        if not head or not head.next or not head.next.next:
            return [-1, -1]
            
        first_cp = -1
        last_cp = -1
        min_dist = float('inf')
        
        prev_val = head.val
        curr = head.next
        idx = 1
        
        while curr.next:
            next_val = curr.next.val
            
            # Check if the current node is a local maxima or local minima
            if (curr.val > prev_val and curr.val > next_val) or \
               (curr.val < prev_val and curr.val < next_val):
                
                # If this is the first critical point we've seen
                if first_cp == -1:
                    first_cp = idx
                else:
                    # The min distance is always between two adjacent critical points
                    min_dist = min(min_dist, idx - last_cp)
                    
                # Update the last seen critical point to the current index
                last_cp = idx
                
            # Shift our pointers forward
            prev_val = curr.val
            curr = curr.next
            idx += 1
            
        # If min_dist is still infinity, we found less than 2 critical points
        if min_dist == float('inf'):
            return [-1, -1]
            
        # Max distance is the gap between the absolute first and absolute last critical points
        max_dist = last_cp - first_cp
        
        return [min_dist, max_dist]