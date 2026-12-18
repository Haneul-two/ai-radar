"""커뮤니티 출처는 기존 우선순위와 네트워크 경계를 유지한다."""
import unittest

from collectors.opportunities.sources import default_sources
from collectors.opportunities.urlsafe import is_fetch_allowed


class CommunityRegistryTest(unittest.TestCase):
    def test_active_sources_and_priority(self):
        # 지피터스는 2026-11-28부터 GitHub 수집 서버의 글 요청을 403으로 막아 2026-11-30 수집을 중단했다(DACON과 같은 처리).
        # Devpost는 2026-12-16부터 상세 페이지를 Cloudflare challenge(HTTP 403)로 막아 2026-12-18 수집을 중단했다(로컬도 403).
        self.assertEqual([s.id for s in default_sources()], [
            'wevity', 'aisummit', 'seocho', 'nvidia', 'aifesta',
            'contestkorea', 'devevent', 'aiexpo', 'lotteax', 'linkareer',
            'modulabs', 'seoulaihub', 'moducon', 'luma', 'majorconf',
        ])

    def test_exact_community_hosts_only(self):
        for host in ('www.gpters.org', 'www.axchallenge.com', 'modulabs.co.kr', 'biz.modulabs.co.kr', 'seoulaihub.kr', 'www.seoulaihub.kr'):
            self.assertTrue(is_fetch_allowed(f'https://{host}/'))
            self.assertFalse(is_fetch_allowed(f'https://evil.{host}/'))
            self.assertFalse(is_fetch_allowed(f'http://{host}/'))
