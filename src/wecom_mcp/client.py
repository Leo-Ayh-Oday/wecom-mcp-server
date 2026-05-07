"""WeCom Bot Client — send rich messages via webhook."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx


@dataclass
class WeComConfig:
    webhook_url: str  # https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxx


class WeComClient:
    def __init__(self, config: WeComConfig | None = None, webhook_url: str = ""):
        url = webhook_url or (config.webhook_url if config else "")
        self._webhook_url = url
        self._session = httpx.Client(timeout=15.0)

    def send_text(self, content: str, mentioned_list: list[str] | None = None) -> dict:
        body: dict[str, Any] = {
            "msgtype": "text",
            "text": {"content": content},
        }
        if mentioned_list:
            body["text"]["mentioned_list"] = mentioned_list
        return self._post(body)

    def send_markdown(self, content: str) -> dict:
        return self._post({
            "msgtype": "markdown",
            "markdown": {"content": content},
        })

    def send_news(self, articles: list[dict]) -> dict:
        """articles: [{"title":"", "description":"", "url":"", "picurl":""}]"""
        return self._post({
            "msgtype": "news",
            "news": {"articles": articles[:8]},
        })

    def send_image(self, base64_data: str, md5_hash: str) -> dict:
        return self._post({
            "msgtype": "image",
            "image": {"base64": base64_data, "md5": md5_hash},
        })

    def send_file(self, media_id: str) -> dict:
        return self._post({
            "msgtype": "file",
            "file": {"media_id": media_id},
        })

    def send_template_card(self, card: dict) -> dict:
        return self._post({
            "msgtype": "template_card",
            "template_card": card,
        })

    def _post(self, body: dict) -> dict:
        if not self._webhook_url:
            return {"errcode": -1, "errmsg": "No webhook URL configured"}
        try:
            r = self._session.post(self._webhook_url, json=body)
            return r.json()
        except Exception as e:
            return {"errcode": -1, "errmsg": str(e)}

    @property
    def is_configured(self) -> bool:
        return bool(self._webhook_url)
