"""Bake reading/theme.css + theme.js into every reading test page (standalone, new design can never go missing). Re-run after importing tests."""
import re,glob
css=open('www/reading/theme.css',encoding='utf-8').read();js=open('www/reading/theme.js',encoding='utf-8').read()
assert '</script' not in js.lower() and '</style' not in css.lower()
n=0
for f in glob.glob('www/reading/*.html'):
    t=open(f,encoding='utf-8').read();o=t
    t=re.sub(r'<link rel="stylesheet" href="theme\.css[^"]*">',lambda m:'<style id="im-theme-css">'+css+'</style>',t,1)
    t=re.sub(r'<script src="theme\.js[^"]*"></script>',lambda m:'<script id="im-theme-js">'+js+'</script>',t,1)
    if t!=o: open(f,'w',encoding='utf-8').write(t);n+=1
print('inlined',n)
