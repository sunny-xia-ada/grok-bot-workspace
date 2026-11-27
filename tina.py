import re,subprocess
for d in ['sat','sun','mon','tue','wed','thu','fri']:
    h=subprocess.run(['curl','-s','-m','20',f'https://app.tinasdancestudios.com/schedule?day={d}'],capture_output=True,text=True).stdout
    t=re.sub(r'<script.*?</script>','',h,flags=re.S)
    t=re.sub(r'<[^>]+>','|',t).replace('&#x27;',"'").replace('&amp;','&')
    t=re.sub(r'\|[\s|]*\|','|',t)
    i=t.find('Sun|')+4; j=t.find("Tina’s Dance Studios|")
    body=t[i:j].replace('|View|','\n').replace('| – |',' – ')
    print('##',d); print(body)
