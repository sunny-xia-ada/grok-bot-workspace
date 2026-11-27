import sys,glob,json,os
sys.path.insert(0,'/workspace/wardrobe')
from rd import load,text
meta={m[3]:m for m in json.load(open('/workspace/wardrobe/ids/meta.json'))}
def emails():
    out={}
    for f in glob.glob('/workspace/agent-tools/*.txt'):
        try: d=load(f)
        except Exception: continue
        if isinstance(d,dict) and 'body' in d and d.get('id') in meta:
            out[meta[d['id']][0]]=d
    return out
