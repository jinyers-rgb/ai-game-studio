# 원자료 수집 데이터/스크립트 (Project 001)

재실행(작업 디렉터리 무관, 표준 라이브러리 + pandas만 사용, 설치 불필요):
```
cd projects/001-market-research/research/data/scripts
python3 collect_search.py 32322 deckbuilding      # <tagid> <slug> [since] — 태그별 목록(2023-01-01 이후까지 최신순)
python3 collect_search.py 3799 visual_novel
python3 sample_details.py deckbuilding 60 30 42   # SteamSpy 60개 / Steam appdetails 30개, 시드 42
python3 sample_details.py visual_novel 60 30 42
python3 aggregate.py                              # -> ../tables_pilot.md
```
- 요청 간격 1.2초 이상, 429/503 시 백오프(common.py). 응답은 `raw/`에 캐시되어 재실행 시 재호출하지 않는다(`raw/`는 .gitignore, 삭제 후 재수집 가능).
- 파일: `list_<slug>.csv`(태그 목록 전수), `sample_spy_*.csv`([외부 추정] 소유자), `sample_store_*.csv`(스토어 appdetails), `tables_pilot.md`(집계).
- 태그 id 확인: `https://store.steampowered.com/tagdata/populartags/english`
- 주의: 수치의 의미·한계는 `pilot-report.md` 참조.
