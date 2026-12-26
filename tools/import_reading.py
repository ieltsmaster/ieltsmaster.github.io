#!/usr/bin/env python3
"""Convert an AI-made reading test (template with inline theme) into a site test page using shared theme.css/theme.js.
usage: import_reading.py SRC.html N   -> www/reading/test-N.html"""
import re,sys
src,n=sys.argv[1],sys.argv[2]
t=open(src,encoding='utf-8').read()
a=t.index('<style>/* IELTS Master - Reading test theme')
b=t.index('<script>',a)            # EXPLAIN_DATA block
c=t.index('<script>/* IELTS Master - Reading test UI layer')
d=t.index('</script>',c)+len('</script>')
t=t[:a]+'<link rel="stylesheet" href="theme.css?v=18">\n'+t[b:c]+'<script src="theme.js?v=20"></script>'+t[d:]
t=re.sub(r'(<title>IELTS REP Test )\d+',r'\g<1>'+n,t,1)
pre='<style id="imPre">html,body{background:#fff!important}body:not(.im-started)>*:not(#imStart){visibility:hidden!important}</style>'
if 'id="imPre"' not in t: t=t.replace('</head>',pre+'\n</head>',1)
open('www/reading/test-%s.html'%n,'w',encoding='utf-8').write(t.rstrip()+'\n')
# force red evidence highlight (site standard)
_p='www/reading/test-%s.html'%n
_t=open(_p,encoding='utf-8').read()
_t=re.sub(r'(\.ans-hl\{background:)#bbf7d0',r'\1#fecaca',_t)
_t=re.sub(r'(\.ans-hl-badge\{[^}]*?background:)#059669',r'\1#dc2626',_t)
open(_p,'w',encoding='utf-8').write(_t)
