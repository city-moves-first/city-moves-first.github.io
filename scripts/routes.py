import json,subprocess,time
g=json.load(open('geo.json'))
O={"에코델타시티(에코델타대로 일대)":(35.1269813,128.9279051),"명지국제신도시(명지국제7로 일대)":(35.0972744,128.9044290)}
D={
"동아대학교병원|권역응급의료센터|부산 서구":(35.12000584,129.0176037),
"인제대학교 부산백병원|권역응급의료센터|부산 부산진구":(g['부산백병원']['lat'],g['부산백병원']['lon']),
"좋은삼선병원|지역응급의료센터|부산 사상구":(35.15056774,129.0081979),
"부산대학교병원|지역응급의료센터|부산 서구":(35.10105418,129.0192221),
"고신대학교복음병원|지역응급의료센터|부산 서구":(35.08029169,129.0157202),
"부산부민병원|지역응급의료센터|부산 북구":(35.21191432,129.0112123),
"김해복음병원|지역응급의료센터|경남 김해시":(g['김해복음병원']['lat'],g['김해복음병원']['lon']),
"조은금강병원|지역응급의료센터|경남 김해시":(g['조은금강병원']['lat'],g['조은금강병원']['lon']),
"명지아동병원|달빛어린이병원(관내)|부산 강서구":(g['명지아동병원']['lat'],g['명지아동병원']['lon']),
"행복한어린이병원|달빛어린이병원(관내)|부산 강서구":(g['행복한어린이병원']['lat'],g['행복한어린이병원']['lon']),
"메디팜유리행약국|공공심야약국(관내)|부산 강서구":(g['메디팜유리행약국']['lat'],g['메디팜유리행약국']['lon']),
}
res=[]
for on,(ola,olo) in O.items():
  for dn,(dla,dlo) in D.items():
    u=f"https://router.project-osrm.org/route/v1/driving/{olo},{ola};{dlo},{dla}?overview=simplified&geometries=geojson"
    for t in range(4):
      r=subprocess.run(['curl','-s','-m','30',u],capture_output=True,text=True).stdout
      try: j=json.loads(r); rt=j['routes'][0]; break
      except Exception: time.sleep(2); rt=None
    if not rt: print('FAIL',on,dn); continue
    name,kind,area=dn.split('|')
    res.append(dict(origin=on,dest=name,kind=kind,area=area,dest_lat=dla,dest_lon=dlo,min=round(rt['duration']/60,1),km=round(rt['distance']/1000,1),geom=rt['geometry']['coordinates']))
    print(on[:6],name,round(rt['duration']/60,1),'분',round(rt['distance']/1000,1),'km')
    time.sleep(1)
json.dump(dict(origins={k:list(v) for k,v in O.items()},routes=res,source="OSRM router.project-osrm.org (OpenStreetMap 도로망, 자유흐름 소요시간)",fetched="2026-12-12"),open('routes.json','w'),ensure_ascii=False)
