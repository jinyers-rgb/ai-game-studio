"""리뷰 본문 폐기(D-007 4: 장기 보관 안 함). raw-mobile/reviews_tmp/ 의 파일과 manifest의 reviews 항목 캐시를 삭제한다.
집계(aggregate_mobile.py reviews)를 끝낸 뒤 실행. 본문이 없는 집계 CSV만 남는다."""
import shutil, sys, mcommon as m
d = m.raw_dir() / "reviews_tmp"
if d.exists():
    n = len(list(d.glob("*.json"))); shutil.rmtree(d); print("deleted", n, "review cache files")
else:
    print("nothing to purge")
