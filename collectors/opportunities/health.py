"""출처 연속 실패 판정. 하루 1회 수집에서 '2회 연속 실패'를 마지막 성공 이후 경과 시간으로 본다.

첫 실패는 전날 성공 뒤 약 24시간(예약 실행 시각이 몇 시간씩 밀림), 이틀째 실패는 약 48시간이 지난다.
그 사이인 36시간을 기준으로 하루짜리 일시 오류는 알리지 않고 이틀째부터 알린다.
"""
from datetime import timedelta

from . import rules

THRESHOLD = timedelta(hours=36)


def persistent_failures(sources, threshold=THRESHOLD):
    """status가 ok가 아니고 마지막 성공이 threshold 이상 지났거나 없으면(시각을 못 읽어도) 연속 실패로 본다."""
    failing = []
    for source in sources:
        if source.get("status") == "ok":
            continue
        checked = rules.parse_iso_datetime(source.get("checkedAt"))
        last = rules.parse_iso_datetime(source.get("lastSuccessAt"))
        if checked is None or last is None or checked - last >= threshold:
            failing.append(source)
    return failing
