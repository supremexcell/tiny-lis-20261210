import bisect
import os
dist = os.listdir('/input')[0]
input = open("/input/" + dist).read().split()
line = open("/output/" + dist[:-2] + 'out', 'w')
for row in range(int(input.pop(0))):
    rows = []
    for row in range(int(input.pop(0))):
        value = int(input.pop(0))
        start = bisect.bisect_left(rows, value)
        rows[start:start + 1] = [value]
    print(len(rows), file = line)