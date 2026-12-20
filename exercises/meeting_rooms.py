import heapq
from exercises._time_intervals import time_intervals

def meeting_rooms(intervals):
    active, maximum = [], 0
    for start, end in time_intervals(intervals):
        while active and active[0] <= start:
            heapq.heappop(active)
        heapq.heappush(active, end)
        maximum = max(maximum, len(active))
    return maximum
