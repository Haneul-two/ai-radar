"""출처 연속 실패 판정. 직전 실행의 상태와 이번 실행의 상태를 비교해 두 번 모두 실패한 출처만 고른다.

시간 간격으로 어림하면 같은 날 수동 재실행의 연속 실패를 놓치고, 예약 실행이 하루 빠지면 첫 실패에 알리게 된다.
첫 실패(일시 오류 가능), 이번에 새로 생긴 출처, 이번에 빠진 출처는 알리지 않는다.
"""


def _failing_ids(sources):
    return {s.get("id") for s in sources if s.get("status") != "ok"}


def persistent_failures(previous, current):
    before = _failing_ids(previous)
    return [s for s in current if s.get("status") != "ok" and s.get("id") in before]
