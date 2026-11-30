"""같은 출처가 직전 실행과 이번 실행에서 연속 실패할 때만 수집 실행을 실패로 표시한다(GitHub 실패 메일 알림)."""
import importlib.util
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from collectors.opportunities.health import persistent_failures

ROOT = Path(__file__).resolve().parent.parent


def src(id='gpters', status='error', message='HTTP 403: https://www.gpters.org/x'):
    return {'id': id, 'name': id, 'url': 'https://example.com', 'status': status, 'checkedAt': '2026-11-29T05:54:43Z',
            'lastSuccessAt': '2026-11-27T06:59:51Z', 'itemCount': 0, 'message': message}


def load_cli():
    spec = importlib.util.spec_from_file_location('check_source_health', ROOT / 'tools' / 'check_source_health.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PersistentFailureTest(unittest.TestCase):
    def test_first_failure_is_not_alerted(self):
        # 2026-11-28 실제 기록: 직전 실행(11-27)은 ok, 이번이 첫 실패라 일시 오류일 수 있어 알리지 않는다.
        self.assertEqual(persistent_failures([src(status='ok')], [src()]), [])

    def test_second_consecutive_failure_is_alerted(self):
        # 2026-11-29 실제 기록: 직전(11-28)과 이번 모두 실패면 알린다. 같은 날 수동 실행이 두 번째여도 같다.
        self.assertEqual([s['id'] for s in persistent_failures([src()], [src()])], ['gpters'])

    def test_blocked_counts_as_failure(self):
        self.assertEqual([s['id'] for s in persistent_failures([src(status='blocked')], [src(status='error')])], ['gpters'])

    def test_recovered_or_new_or_removed_sources_are_not_alerted(self):
        previous = [src(id='nvidia'), src(id='gpters')]
        current = [src(id='nvidia', status='ok'), src(id='newsource')]  # nvidia 복구, newsource 첫 실패, gpters 제거
        self.assertEqual(persistent_failures(previous, current), [])

    def test_missing_previous_status_alerts_nothing(self):
        self.assertEqual(persistent_failures([], [src()]), [])


class CliTest(unittest.TestCase):
    def run_cli(self, previous, current):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for name, sources in (('prev.json', previous), ('cur.json', current)):
                path = Path(tmp) / name
                if sources is not None:
                    path.write_text(json.dumps({'lastAttemptAt': '2026-11-29T05:54:43Z', 'sources': sources}), encoding='utf-8')
                paths.append(str(path))
            out = StringIO()
            with redirect_stdout(out):
                code = load_cli().main(paths)
            return code, out.getvalue()

    def test_exit_code_and_github_annotation(self):
        code, out = self.run_cli([src()], [src(message='줄\n바꿈 100%'), src(id='wevity', status='ok')])
        self.assertEqual(code, 1)
        lines = out.splitlines()
        self.assertTrue(lines[0].startswith('::error title=출처 연속 실패::gpters'), lines[0])
        self.assertIn('줄%0A바꿈 100%25', lines[0])  # GitHub 명령 문법이 깨지지 않게 줄바꿈·%를 이스케이프한다
        self.assertIn('연속 실패 출처 1곳 / 전체 2곳', out)

    def test_first_failure_passes(self):
        code, out = self.run_cli([src(status='ok')], [src()])
        self.assertEqual(code, 0)
        self.assertIn('연속 실패 출처 0곳 / 전체 1곳', out)

    def test_missing_previous_file_passes(self):
        code, out = self.run_cli(None, [src()])
        self.assertEqual(code, 0)
        self.assertIn('직전 상태 파일 없음', out)


if __name__ == '__main__':
    unittest.main()
