"""같은 출처가 2회 연속 실패하면 종료 코드 1로 끝내 GitHub 수집 실행을 실패로 표시한다(실패 메일 알림).

사용: python tools/check_source_health.py [data/ingest-status.json]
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


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    path = Path(argv[0]) if argv else ROOT / "data" / "ingest-status.json"
    sources = json.loads(path.read_text(encoding="utf-8"))["sources"]
    failing = persistent_failures(sources)
    for s in failing:
        detail = f"{s['id']} 마지막 성공 {s.get('lastSuccessAt') or '없음'} · {s.get('message', '')}"
        print(f"::error title=출처 연속 실패::{_escape(detail)}")
    print(f"연속 실패 출처 {len(failing)}곳 / 전체 {len(sources)}곳")
    return 1 if failing else 0


if __name__ == "__main__":
    raise SystemExit(main())
