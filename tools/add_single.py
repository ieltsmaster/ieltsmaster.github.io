#!/usr/bin/env python3
# usage: python3 tools/add_single.py N "Title" "date"  -> appends entry to www/reading/data/single.js, bumps sw cache
import sys,re
n,t,d=sys.argv[1:4]
p='www/reading/data/single.js';s=open(p).read()
if re.search(r'\{ n: %s,'%n,s):sys.exit('exists')
i=s.rindex('];');s=s[:i]+'  { n: %s, t: "%s", d: "%s", free: true },\n'%(n,t,d)+s[i:];open(p,'w').write(s)
w=open('www/sw.js').read();m=re.search(r'im-v(\d+)',w);open('www/sw.js','w').write(w.replace(m.group(0),'im-v%d'%(int(m.group(1))+1),1))
import subprocess;subprocess.run(['node','tools/make_single_meta.js'])
