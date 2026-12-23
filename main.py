import glob as g,re
i,=g.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(i).read()))),file=open('/output'+i[6:-2]+'out','w'))
