class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        # Difference array approach
        diff = [0] * (n + 2)
        
        for first, last, seats in bookings:
            diff[first] += seats
            diff[last + 1] -= seats
        
        result = []
        curr = 0
        for i in range(1, n + 1):
            curr += diff[i]
            result.append(curr)
        
        return result