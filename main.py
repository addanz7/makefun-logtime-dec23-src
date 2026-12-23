import os,re
f=next(x for x in sorted(os.listdir('/input'))if x.endswith('.in'))
open('/output/'+f[:-2]+'out','w').write(f"{sum(map(int,re.findall(r'took=(\d+)ms',open('/input/'+f).read())))}")
