import re,glob
f,=glob.glob('/input/*')
open('/out'+f[3:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\\d+)ms',open(f).read())))))