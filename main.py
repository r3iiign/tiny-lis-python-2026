import bisect, os
f, = os.listdir('/input')
w = open('/output/'+f[:-2]+'out', 'w')
for line in [*open('/input/'+f)][2::2]:
 t = []
 for n in map(int, line.split()):
  i = bisect.bisect_left(t, n)
  t[i:i+1] = n,
 print(len(t), file=w)
