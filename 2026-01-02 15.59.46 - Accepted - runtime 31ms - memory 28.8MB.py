class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        # Use difference array
        diff = [0] * (n + 1)
        
        for first, last, seats in bookings:
            diff[first - 1] += seats
            if last < n:
                diff[last] -= seats
        
        # Calculate prefix sum
        result = []
        current = 0
        for i in range(n):
            current += diff[i]
            result.append(current)
        
        return result