"""같은 출처가 직전 실행과 이번 실행에서 연속 실패하면 종료 코드 1로 끝내 GitHub 수집 실행을 실패로 표시한다(실패 메일 알림).

사용: python tools/check_source_health.py <직전 ingest-status.json> [이번 ingest-status.json]
직전 파일이 없으면(첫 실행 등) 아무것도 알리지 않는다.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from collectors.opportunities.health import persistent_failures  # noqa: E402


def _escape(text):
    """GitHub workflow 명령 문법이 깨지지 않게 %·줄바꿈을 이스케이프한다."""
    return str(text).replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def _sources(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))["sources"]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print("사용: python tools/check_source_health.py <직전 ingest-status.json> [이번 ingest-status.json]")
        return 2
    if not Path(argv[0]).is_file():
        print(f"직전 상태 파일 없음({argv[0]}): 연속 실패를 판정하지 않습니다.")
        return 0
    current = _sources(argv[1] if len(argv) > 1 else ROOT / "data" / "ingest-status.json")
    failing = persistent_failures(_sources(argv[0]), current)
    for s in failing:
        detail = f"{s['id']} 마지막 성공 {s.get('lastSuccessAt') or '없음'} · {s.get('message', '')}"
        print(f"::error title=출처 연속 실패::{_escape(detail)}")
    print(f"연속 실패 출처 {len(failing)}곳 / 전체 {len(current)}곳")
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())
