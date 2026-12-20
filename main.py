import glob,re
q,=glob.glob("/input/*")
open(f"/output{q[6:-2]}out","w").write(str(sum(map(int,re.findall("took=(\d+)ms",open(q).read())))))