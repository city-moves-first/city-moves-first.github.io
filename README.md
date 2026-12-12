# 응급실 없는 1년 반, 도시가 먼저 움직입니다 — 시뮬레이터

2026 국가시범도시 AI 아이디어·기술 공모전 Track 01(서비스 4-3, 부산 에코델타시티) 제안의 작동 시제품입니다.

- 바로 보기: https://city-moves-first.github.io/ (로그인 없이 작동)
- 시연영상: https://city-moves-first.github.io/media/demo.mp4 (1080p, 82초)

## 무엇을 보여 주나

119 출동이 단지에 닿으면 통합플랫폼이 로봇 작업 미루기 → 차단기 신호로 승강기 1대 1층 대기(AI가 동별 호출 시점 계산) → 환자 층 직행 → 처치 후 직행 → 해제를 차례로 실행할 때, 「지금」과 「제안」의 환자 접촉 시간을 몬테카를로 2,000회로 비교합니다. 단지·층·시각·정차 시간·차단기 신호 유무·라인당 승강기 수·로봇 사용률을 바꾸면 바로 다시 계산합니다.

## 연결한 데이터

| 데이터 | 파일 |
|---|---|
| 부산광역시_강서구_공동주택현황 | data/gangseo_apts.csv |
| 부산광역시_강서구_병의원 현황 | data/gangseo_clinics.csv |
| 부산광역시_종합병원 현황(위경도) | data/busan_general_hosp.csv |
| 부산광역시_공공심야약국 | data/busan_night_pharm.csv |
| 보건복지부_응급의료기관 수_시도별 | data/er_count_sido.csv |
| 소방청_119안전센터별 구급차 정보 | data/ambulance_centers.csv |
| 소방청_심정지환자 출동 현황 | data/cardiac_dispatch.csv |
| OSRM 경로·Nominatim 좌표(OpenStreetMap) | data/routes.json, data/geo.json |

공공데이터포털 파일데이터는 scripts/dl.py, 경로는 scripts/routes.py(OSRM, 정체 없는 최소 시간)로 만들었습니다.

## 가정값

화면에 「가정」으로 표시한 값(중간 정차 시간, 출근 상행 정차 비율, 차단기→동 입구 이동시간, 로봇 승강기 사용률 등)은 산식과 함께 공개하고 직접 바꿀 수 있습니다. 실제 값은 도입 후 운행기록으로 확정합니다.

이 화면은 제안을 설명하기 위한 시뮬레이터이며 실제 의료 안내가 아닙니다. 응급 상황에서는 119에 신고하십시오.
