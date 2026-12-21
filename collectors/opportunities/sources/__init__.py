"""소스 레지스트리. 순서는 중복 URL 충돌 시 우선순위다.

수집을 중단한 출처(어댑터는 보존): dacon(2026-11-11, AWS WAF challenge), gpters(2026-11-30, 수집 서버 글 요청 HTTP 403),
devpost(2026-12-18, 상세 페이지 Cloudflare challenge HTTP 403).
"""
from . import aiexpo, aifesta, aisummit, contestkorea, devevent, linkareer, lotteax, luma, majorconf, moducon, modulabs, nvidia, seocho, seoulaihub, wevity
from .base import SourceSpec


def default_sources():
    return [
        SourceSpec(m.SOURCE_ID, m.SOURCE_NAME, m.SOURCE_URL, m.collect)
        for m in (wevity, aisummit, seocho, nvidia, aifesta, contestkorea, devevent, aiexpo, lotteax, linkareer, modulabs, seoulaihub, moducon, luma, majorconf)
    ]
