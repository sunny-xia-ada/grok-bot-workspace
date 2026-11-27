W='/workspace/wardrobe/'
SRC=W+'build_page.py'
if 'build_page_combo.py' in open(SRC,encoding='utf-8').read(2000): SRC='/workspace/backups/build_page_pre_combo_20261112.py'   # already swapped in: regenerate from the pre-combo backup
L=open(SRC,encoding='utf-8').read().split('\n')
def ln(pred,start=0):
    for i in range(start,len(L)):
        if pred(L[i]):return i
    raise SystemExit('marker not found')
iCSS=ln(lambda s:s=="CSS=r\'\'\'");iCSSe=ln(lambda s:s=="\'\'\'",iCSS+1)
iJS=ln(lambda s:s=="JS=r\'\'\'");iPaint=ln(lambda s:s.startswith('function paint('),iJS)
iJSe=ln(lambda s:s=="\'\'\'",iPaint);iHTML=ln(lambda s:s.startswith("HTML=\'\'\'"),iJSe)
iPWA=ln(lambda s:s.startswith('# ---- PWA / home-screen assets'),iHTML)
HDR="""# build_page_combo.py — black-pink SIMPLE skin (one outfit per screen: big photo, round item thumbs + name sheet, 3 buttons) of build_page.py.
# Same data, rec_ids, feedback API, shuffle, camera, version.json + auto-update as build_page.py.
#   COMBO_PREVIEW=1  -> writes ONLY <COMBO_OUT or /tmp/wardrobe-site/preview>/index.html + version.json (noindex, PV suffixed -combo).
#   default          -> drop-in for build_page.py: writes yidans-pink-wardrobe.html, version.json, manifest (what deploy_site.sh ships).
# Generated from build_page.py + combo_src/ by combo_src/gen_combo.py."""
head='\n'.join(L[:iCSS]).replace("# -*- coding: utf-8 -*-","# -*- coding: utf-8 -*-\n"+HDR,1)
css='\n'.join(L[iCSS+1:iCSSe]).replace('background:#fff','background:var(--card)')
js_keep='\n'.join(L[iJS+1:iPaint])
mid='\n'.join(L[iJSe+1:iHTML])
assert 'AUTOUPD=' in mid and 'PAGEV=' in mid
mid=mid.replace('\nWXMETA=',"\nif PREVIEW: PAGEV=PAGEV+'-combo'   # preview builds get their own version so they never collide with the live one\nWXMETA=",1)
assert "PAGEV+'-combo'" in mid
tpl=open(W+'combo_src/template.txt',encoding='utf-8').read()
out=head+'\n'+tpl.replace('@@CSS@@',css).replace('@@CCSS@@',open(W+'combo_src/combo.css',encoding='utf-8').read()).replace('@@JSKEEP@@',js_keep).replace('@@CJS@@',open(W+'combo_src/combo.js',encoding='utf-8').read()).replace('@@MID@@',mid)
out+='\n'+'\n'.join(L[iPWA:])+'\n'
open(W+'build_page_combo.py','w',encoding='utf-8').write(out)
print('wrote build_page_combo.py',len(out))
