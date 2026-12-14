import os, bisect
file = os.listdir('/input')[0]
t = map(int, open('/input/' + file).read().split())
out = open('/output/' + file[:-2] + 'out', 'w')
for i in range(next(t)):
    d = []
    for i in range(next(t)):
        x = next(t)
        j = bisect.bisect_left(d, x)
        d[j: j + 1] = x,
    print(len(d), file = out)