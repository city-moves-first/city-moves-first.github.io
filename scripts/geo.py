import json,subprocess,urllib.parse,time,sys
Q={
 "부산백병원":["인제대학교 부산백병원","부산광역시 부산진구 복지로 75"],
 "김해복음병원":["김해복음병원","경상남도 김해시 활천로 33"],
 "조은금강병원":["조은금강병원","경상남도 김해시 김해대로 1814"],
 "갑을녹산병원":["갑을녹산병원","부산광역시 강서구 녹산산단321로 24-8"],
 "명지아동병원":["부산광역시 강서구 명지국제8로 240"],
 "행복한어린이병원":["부산광역시 강서구 명지국제1로 25"],
 "메디팜유리행약국":["부산광역시 강서구 낙동북로 74"],
 "에코델타 호반써밋":["에코델타 호반써밋 스마트시티","에코델타시티 호반써밋"],
 "에코델타 수자인":["에코델타 스마트시티 수자인"],
 "e편한세상 에코델타 센터포인트":["e편한세상 에코델타 센터포인트"],
 "강서자이 에코델타":["강서자이 에코델타"],
 "푸르지오 센터파크":["에코델타시티 푸르지오 센터파크"],
 "푸르지오 린":["에코델타시티 푸르지오 린"],
 "에코델타시티":["에코델타시티 부산","강동동 부산 강서구"],
 "명지국제신도시":["명지동 부산 강서구"],
 "스마트빌리지":["부산 스마트빌리지 에코델타시티","에코델타 스마트빌리지"],
}
out={}
for k,qs in Q.items():
  for q in qs:
    u="https://nominatim.openstreetmap.org/search?format=json&limit=1&countrycodes=kr&q="+urllib.parse.quote(q)
    r=subprocess.run(['curl','-s','-m','20','-A','smartcity-contest-demo/1.0',u],capture_output=True,text=True).stdout
    time.sleep(1.2)
    try: j=json.loads(r)
    except: j=[]
    if j: out[k]=dict(q=q,lat=float(j[0]['lat']),lon=float(j[0]['lon']),name=j[0]['display_name'][:80]); break
  print(k, out.get(k))
json.dump(out,open('geo.json','w'),ensure_ascii=False,indent=1)
