import json,re,html,sys
def load(p):
    s=open(p,encoding='utf-8').read()
    i=s.index('{'); j=s.rindex('}')
    return json.loads(s[i:j+1])
def text(b):
    b=re.sub(r'<(script|style).*?</\1>','',b,flags=re.S)
    t=re.sub(r'<[^>]+>','\n',b); t=html.unescape(t)
    return re.sub(r'[ \t\xa0]+',' ',re.sub(r'\n\s*\n+','\n',t))
if __name__=='__main__':
    d=load(sys.argv[1]); b=d['body']['content']
    print(d['subject'],d['receivedDateTime'])
    print(text(b)[:int(sys.argv[2]) if len(sys.argv)>2 else 3000])
    if len(sys.argv)>3: print(re.findall(r'(?:src|href)="([^"]+)"',b))
