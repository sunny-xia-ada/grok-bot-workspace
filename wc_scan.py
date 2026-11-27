import json,re,sys
t=open(sys.argv[1]).read()
i=t.find('{');d=json.loads(t[i:t.rfind('}')+1])
v=d['value'];print(len(v),v[0]['receivedDateTime'],v[-1]['receivedDateTime'])
for m in v:
  a=m.get('from',{}).get('emailAddress',{}).get('address','')
  if a!='hello@email.wconcept.com' or re.search(r'order|ship|deliver|refund|cancel|return|receipt',m['subject'],re.I): print(m['receivedDateTime'],a,m['subject'],m['id'])
print(d.get('@odata.nextLink'))
