# -*- coding: utf-8 -*-
# Generate build_page_closet.py from the pre-skin data/JS layer + closet_src/.
#
# Production as of 2026-11-15 is the closet hanger design: daily_refresh.py calls
# build_page.py, which must be a copy of the generated closet builder.
#
# To regenerate the production builder after a data/JS fix:
#   1. Patch the pre-skin layer
#        /workspace/backups/build_page_pre_closet_golive_20261115.py
#      (or a newer pre-skin backup). Do not hand-edit the skin in build_page.py
#      and then re-run this script — after go-live, build_page.py IS the skin,
#      so this script re-slices from the pre-skin backup.
#   2. python3 /workspace/wardrobe/closet_src/gen_closet.py
#      — writes /workspace/wardrobe/build_page_closet.py
#   3. cp /workspace/wardrobe/build_page_closet.py /workspace/wardrobe/build_page.py
#
# Build modes (same in build_page.py and build_page_closet.py):
#   default                -> yidans-pink-wardrobe.html + version.json + manifest
#                            (YYYYMMDD-dN, no -combo). deploy_site.sh copies to site root.
#   CLOSET_PREVIEW=1 or COMBO_PREVIEW=1
#                          -> ONLY <COMBO_OUT or /tmp/wardrobe-site/preview>/index.html
#                            + version.json (noindex, PV suffixed -combo).
#                            Refuses to write the site root.
import os
W='/workspace/wardrobe/'
PRE_SKIN='/workspace/backups/build_page_pre_closet_golive_20261115.py'
PRE_SKIN_FALLBACK='/workspace/backups/build_page_pre_combo_20261112.py'
SRC=W+'build_page.py'
head=open(SRC,encoding='utf-8').read(2000)
if 'build_page_combo.py' in head or 'build_page_closet.py' in head or ' closet hanger' in head:
    SRC=PRE_SKIN if os.path.exists(PRE_SKIN) else PRE_SKIN_FALLBACK
L=open(SRC,encoding='utf-8').read().split('\n')
def ln(pred,start=0):
    for i in range(start,len(L)):
        if pred(L[i]):return i
    raise SystemExit('marker not found: '+getattr(pred,'__name__',str(pred)))
iCSS=ln(lambda s:s=="CSS=r\'\'\'");iCSSe=ln(lambda s:s=="\'\'\'",iCSS+1)
iJS=ln(lambda s:s=="JS=r\'\'\'");iPaint=ln(lambda s:s.startswith('function paint('),iJS)
iJSe=ln(lambda s:s=="\'\'\'",iPaint);iHTML=ln(lambda s:s.startswith("HTML=\'\'\'"),iJSe)
iPWA=ln(lambda s:s.startswith('# ---- PWA / home-screen assets'),iHTML)
HDR="""# build_page_closet.py — closet hanger skin (production as of 2026-11-15).
# Same data, rec_ids, feedback API, shuffle, camera, version.json + auto-update as the pre-skin builder.
#   default -> writes yidans-pink-wardrobe.html + version.json + manifest (YYYYMMDD-dN).
#   COMBO_PREVIEW=1 or CLOSET_PREVIEW=1 -> writes ONLY <COMBO_OUT or /tmp/wardrobe-site/preview>/index.html + version.json
#     (noindex, PV suffixed -combo). Refuses to write the site root.
# Generated from the pre-skin builder + closet_src/ by closet_src/gen_closet.py."""
head='\n'.join(L[:iCSS]).replace("# -*- coding: utf-8 -*-","# -*- coding: utf-8 -*-\n"+HDR,1)
css='\n'.join(L[iCSS+1:iCSSe]).replace('background:#fff','background:var(--card)')
js_keep='\n'.join(L[iJS+1:iPaint])
mid='\n'.join(L[iJSe+1:iHTML])
assert 'AUTOUPD=' in mid and 'PAGEV=' in mid
mid=mid.replace('\nWXMETA=',"\nif PREVIEW: PAGEV=PAGEV+'-combo'   # preview builds get their own version so they never collide with the live one\nWXMETA=",1)
assert "PAGEV+'-combo'" in mid
tpl=open(W+'closet_src/template.txt',encoding='utf-8').read()
out=head+'\n'+tpl.replace('@@CSS@@',css).replace('@@CCSS@@',open(W+'closet_src/closet.css',encoding='utf-8').read()).replace('@@JSKEEP@@',js_keep).replace('@@CJS@@',open(W+'closet_src/closet.js',encoding='utf-8').read()).replace('@@MID@@',mid)
out+='\n'+'\n'.join(L[iPWA:])+'\n'
open(W+'build_page_closet.py','w',encoding='utf-8').write(out)
print('wrote build_page_closet.py',len(out),'from',SRC)
