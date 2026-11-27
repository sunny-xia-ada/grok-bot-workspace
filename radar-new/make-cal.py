# Builds the calendar-view PREVIEW from the live index.html (data block untouched).
D='/workspace/radar-new/cal/'
rd=lambda f:open(D+f,encoding='utf-8').read()
h=open('/workspace/seattle-events/index.html',encoding='utf-8').read()
i0=h.index('const DAYS=');i1=h.index('let S=')
def sub(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
toggle='<div class="vw" role="group" aria-label=" visual image"><span class="vl">VIEW</span><button class="on" id="vwl" type="button" aria-pressed="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="square"><path d="M4 6h16M4 12h16M4 18h16"/></svg> list </button><button id="vwc" type="button" aria-pressed="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><rect x="3.5" y="5" width="17" height="15.5" rx="1.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg> calendar </button></div>\n<div id="calw"></div>\n'
h=sub(h,'</header>\n<section class="picks">','</header>\n'+toggle+'<section class="picks">')
h=sub(h,'<div class="fl"> date </div>','<div class="fl" id="dl"> date </div>')
h=sub(h,'</style>',rd('cal.css')+'</style>')
h=sub(h,'</div><script>\nconst DAYS=','</div><div id="shw"><div class="shb"></div><div class="sh" role="dialog" aria-modal="true"></div></div><script>\nconst DAYS=')
h=sub(h,'if(typeof init==="function")init();render(1);',rd('cal.js')+'if(typeof init==="function")init();render(1);')
o0=h.index('const DAYS=');o1=h.index('let S=')
assert h[o0:o1]==open('/workspace/seattle-events/index.html',encoding='utf-8').read()[i0:i1]
open('/workspace/radar-B-cal.html','w',encoding='utf-8').write(h)
print(len(h.encode()))
