import glob,re
g,=glob.glob('/input/*')
open(f'/output/{g[7:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(g).read())))))