import sys
D='/workspace/radar-new/'
rd=lambda f:open(D+f,encoding='utf-8').read()
core=rd('core.js');core,tail=core.rstrip('\n').rsplit('\n',1);core+='\n';tail+='\n';more=rd('more.html');foot=rd('footer.html')
DES={'A':dict(tc='#070b22'),'B':dict(tc='#F3EAD8'),'C':dict(tc='#F6F2FF'),'D':dict(tc='#F7F3EA'),'E':dict(tc='#FFFFFF')}
ONLY=sys.argv[1] if len(sys.argv)>1 else 'ABCDE'
VAR=sys.argv[2] if len(sys.argv)>2 else 'cd'
for k,v in DES.items():
    if k not in ONLY: continue
    css=rd(k+'.css');shell=rd(k+'.shell.html').replace('@@MORE@@',more).replace('@@FOOT@@',foot);js=rd(k+'.js')
    for n in VAR:
        src=f'/workspace/radar-index-1102{n}.html';dst=f'/workspace/radar-{k}-{n}.html'
        h=open(src,encoding='utf-8').read()
        pre=h[:h.index('<style>')].replace('content="#ffd6e5"','content="%s"'%v['tc'])
        i0=h.index('const DAYS=');i1=h.index('let S=')
        out=pre+'<style>\n'+css+shell+h[i0:i1]+core+js+tail+'</script><script src="push.js" defer></script></body></html>\n'
        assert out.count('let S=')==1 and out.index('let S=')>out.index('const DAYS=')
        open(dst,'w',encoding='utf-8').write(out)
        o=open(dst,encoding='utf-8').read();assert o[o.index('const DAYS='):o.index('let S=')]==h[i0:i1]
        print(dst,len(out.encode()))
