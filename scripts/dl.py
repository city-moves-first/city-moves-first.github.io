import re,sys,json,subprocess,urllib.parse
pk=sys.argv[1]; out=sys.argv[2]
p=subprocess.run(['curl','-s','--retry','3','-m','40',f'https://www.data.go.kr/data/{pk}/fileData.do'],capture_output=True,text=True).stdout
m=re.search(r"fn_fileDataDown\('(\d+)', '([^']+)', '([^']*)','(\d+)', '(\d+)'\)",p)
if not m: print('no button'); sys.exit(1)
d=dict(publicDataDetailPk=m.group(2),publicDataPk=m.group(1),atchFileId=m.group(3),fileDetailSn=m.group(4),publicDataTyCode='PR0051')
r=subprocess.run(['curl','-s','-m','40','-X','POST','https://www.data.go.kr/tcs/dss/selectFileDataDownload.do','--data',urllib.parse.urlencode(d)],capture_output=True,text=True).stdout
j=json.loads(r)
if not j.get('status'): print(r[:300]); sys.exit(1)
a,sn=j['atchFileId'],j['fileDetailSn']
info=j['dataSetFileDetailInfo']; print(info.get('dataNm'), info.get('atchFileExtsn',''), info.get('updtDt',''))
subprocess.run(['curl','-s','-m','90','-L','-o',out,f'https://www.data.go.kr/cmm/cmm/fileDownload.do?atchFileId={a}&fileDetailSn={sn}&dataNm={urllib.parse.quote(info.get("dataNm",""))}'])
