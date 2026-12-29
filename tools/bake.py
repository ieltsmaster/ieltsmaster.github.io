#!/usr/bin/env python3
"""Bake the new design into www/index.html: build without bake, load in Chromium (guest, empty storage),
capture #app innerHTML after the skin ran -> designs/baked-app.html, rebuild with it. Run after any design/skin change.
usage: python3 tools/bake.py   (needs nothing running; starts its own server on 8766)"""
import os,subprocess,sys,time
if os.path.exists('designs/baked-app.html'):os.remove('designs/baked-app.html')
subprocess.run(['python3','tools/build_www.py'],check=True,env=dict(os.environ,NOBAKE='1'))
srv=subprocess.Popen(['python3','-m','http.server','8766'],cwd='www',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();cx=b.new_context(viewport={'width':420,'height':900},service_workers='block');pg=cx.new_page()
        pg.goto('http://localhost:8766/',wait_until='domcontentloaded');pg.wait_for_selector('#skhero',timeout=15000);pg.wait_for_timeout(2500)
        h=pg.evaluate("document.getElementById('app').innerHTML")
        b.close()
finally:srv.terminate()
open('designs/baked-app.html','w',encoding='utf-8').write(h)
subprocess.run(['python3','tools/build_www.py'],check=True)
print('baked',len(h))
