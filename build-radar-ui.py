import sys,os
D='/workspace/radar-ui/'
css=open(D+'style.css').read();shell=open(D+'shell.html').read();app=open(D+'app.js').read()
for src,dst in [('/workspace/radar-index-1102c.html','/workspace/radar-index-1102c-ui.html'),('/workspace/radar-index-1102d.html','/workspace/radar-index-1102d-ui.html')]:
    h=open(src,encoding='utf-8').read()
    pre=h[:h.index('<style>')].replace('content="#ffd6e5"','content="#FFF1F6"')
    early='<script>try{var t=localStorage.getItem("yidanWardrobeTheme");if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>'
    i0=h.index('const DAYS=');i1=h.index('let S=')
    out=pre+early+'<style>\n'+css+shell+h[i0:i1]+app
    open(dst,'w',encoding='utf-8').write(out)
    # verify data block identical
    o=open(dst,encoding='utf-8').read()
    assert o[o.index('const DAYS='):o.index('let S=')]==h[i0:i1]
    print(dst,len(out))
