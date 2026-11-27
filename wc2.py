import json,re,sys,collections
t=open(sys.argv[1]).read();d=json.loads(t[t.find('{'):t.rfind('}')+1])
v=d['value'];print(sys.argv[1][:6],len(v),v[0]['receivedDateTime'] if v else '',v[-1]['receivedDateTime'] if v else '','NEXT' if d.get('@odata.nextLink') else 'end')
c=collections.Counter(m.get('from',{}).get('emailAddress',{}).get('address') for m in v);print(c.most_common(15))
pat=re.compile(r'(?i)w\.?\s?concept|더블유컨셉|wconcept')
brands=re.compile(r'(?i)\b(MARGESHERWOOD|FACADE PATTERN|LEFTSEOUL|DUNST|ESCAPEFROM|LOEUVRE|MOHAN|TREEMINGBIRD|PAKUA|FRONTROW|RECTO|OSOI|AHNI|LEESLE|KINDERSALMON|MANGOMANYPLEASE|SIYAZU|TILLIDIE|NILBY P|CHERIEXX|MEMUA|PAVEA|MINJUKIM|NOTHING WRITTEN|SINCETHEN|LA KOSMO|IVANAHELSINKI|ATELIER DE LUMEN|GROVE|MU:ARVO|ARTIST KOMPLEX)\b')
for m in v:
  b=m['body']['content'];s=m['subject']
  if pat.search(b+s) or (sys.argv[2:]==["b"] and brands.search(b+s) and "27492581410" not in m["from"]["emailAddress"]["address"]):
    print('HIT',m['receivedDateTime'],m['from']['emailAddress']['address'],s[:80])
print(d.get('@odata.nextLink'))
