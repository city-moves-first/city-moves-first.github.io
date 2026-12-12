import re,html,sys,urllib.parse,subprocess
kw=sys.argv[1]
u="https://www.data.go.kr/tcs/dss/selectDataSetList.do?dType=FILE&perPage=40&keyword="+urllib.parse.quote(kw)
t=subprocess.run(['curl','-s','-m','40',u],capture_output=True,text=True).stdout
for m in re.finditer(r'<a href="/data/(\d+)/fileData\.do">(.*?)</a>.*?제공기관</strong>(.*?)</li>.*?수정일</strong>(.*?)</li>',t,re.S):
    f=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub(r'<.*?>','',s))).strip()
    print(m.group(1),'|',f(m.group(2)),'|',f(m.group(3)),'|',f(m.group(4)))
