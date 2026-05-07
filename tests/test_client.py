"""Tests for WeCom MCP Server client."""

import pytest

from wecom_mcp import WeComClient, WeComConfig


@pytest.fixture
def client():
    return WeComClient(webhook_url="https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=test")


class TestWeComConfig:
    def test_config(self):
        cfg = WeComConfig(webhook_url="https://example.com/webhook?key=abc")
        assert cfg.webhook_url == "https://example.com/webhook?key=abc"


class TestWeComClient:
    def test_not_configured(self):
        c = WeComClient()
        assert not c.is_configured

    def test_configured(self, client):
        assert client.is_configured

    def test_send_text(self, client):
        r = client.send_text("Hello World")
        assert "errcode" in r

    def test_send_markdown(self, client):
        r = client.send_markdown("## Title\n- item 1\n- item 2")
        assert "errcode" in r

    def test_send_news(self, client):
        articles = [{"title": "Test", "url": "https://example.com"}]
        r = client.send_news(articles)
        assert "errcode" in r

    def test_send_image(self, client):
        r = client.send_image("base64data", "abc123")
        assert "errcode" in r

    def test_send_file(self, client):
        r = client.send_file("media_id_123")
        assert "errcode" in r

    def test_send_template_card(self, client):
        card = {
            "card_type": "text_notice",
            "main_title": {"title": "Hello"},
        }
        r = client.send_template_card(card)
        assert "errcode" in r

    def test_send_text_with_mentions(self, client):
        r = client.send_text("Hello @user", mentioned_list=["user1", "user2"])
        assert "errcode" in r

    def test_no_webhook_returns_error(self):
        c = WeComClient()
        r = c.send_text("test")
        assert r["errcode"] != 0


class TestServerTools:
    def test_tools_defined(self):
        from wecom_mcp.server import TOOLS
        names = {t.name for t in TOOLS}
        assert "wecom_send_text" in names
        assert "wecom_send_markdown" in names
        assert "wecom_send_news" in names
        assert "wecom_send_image" in names
        assert "wecom_send_template_card" in names
