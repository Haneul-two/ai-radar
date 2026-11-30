"""같은 출처가 2회 연속 실패할 때만 수집 실행을 실패로 표시한다(GitHub 실패 메일 알림)."""
import importlib.util
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from collectors.opportunities.health import persistent_failures

ROOT = Path(__file__).resolve().parent.parent


def src(id='gpters', status='error', checked='2026-11-29T05:54:43Z', last='2026-11-27T06:59:51Z', message='HTTP 403: https://www.gpters.org/x'):
    return {'id': id, 'name': id, 'url': 'https://example.com', 'status': status, 'checkedAt': checked,
            'lastSuccessAt': last, 'itemCount': 0, 'message': message}


def load_cli():
    spec = importlib.util.spec_from_file_location('check_source_health', ROOT / 'tools' / 'check_source_health.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PersistentFailureTest(unittest.TestCase):
    def test_first_day_failure_is_not_alerted(self):
        # 2026-11-28 실제 기록: 전날 06:59 성공 후 첫 실패(약 24시간)는 일시 오류일 수 있어 알리지 않는다.
        self.assertEqual(persistent_failures([src(checked='2026-11-28T06:35:04Z')]), [])

    def test_second_day_failure_is_alerted(self):
        # 2026-11-29 실제 기록: 이틀째 실패(약 47시간)면 알린다.
        self.assertEqual([s['id'] for s in persistent_failures([src()])], ['gpters'])

    def test_ok_sources_and_recent_success_are_ignored(self):
        sources = [src(id='wevity', status='ok', last='2026-11-29T05:54:43Z'), src(id='nvidia', checked='2026-11-29T05:54:43Z', last='2026-11-28T06:35:04Z')]
        self.assertEqual(persistent_failures(sources), [])

    def test_blocked_and_never_succeeded_sources_are_alerted(self):
        sources = [src(id='a', status='blocked'), src(id='b', last=None), src(id='c', checked='깨진 값')]
        self.assertEqual([s['id'] for s in persistent_failures(sources)], ['a', 'b', 'c'])


class CliTest(unittest.TestCase):
    def run_cli(self, sources):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'ingest-status.json'
            path.write_text(json.dumps({'lastAttemptAt': '2026-11-29T05:54:43Z', 'sources': sources}), encoding='utf-8')
            out = StringIO()
            with redirect_stdout(out):
                code = load_cli().main([str(path)])
            return code, out.getvalue()

    def test_exit_code_and_github_annotation(self):
        code, out = self.run_cli([src(message='줄\n바꿈 100%'), src(id='wevity', status='ok', last='2026-11-29T05:54:43Z')])
        self.assertEqual(code, 1)
        lines = out.splitlines()
        self.assertTrue(lines[0].startswith('::error title=출처 연속 실패::gpters'), lines[0])
        self.assertIn('줄%0A바꿈 100%25', lines[0])  # GitHub 명령 문법이 깨지지 않게 줄바꿈·%를 이스케이프한다
        self.assertIn('연속 실패 출처 1곳 / 전체 2곳', out)

    def test_all_healthy_passes(self):
        code, out = self.run_cli([src(status='ok', last='2026-11-29T05:54:43Z')])
        self.assertEqual(code, 0)
        self.assertIn('연속 실패 출처 0곳 / 전체 1곳', out)


if __name__ == '__main__':
    unittest.main()
