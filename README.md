# WeCom MCP Server

**AI Agent 直连企业微信 — 文本/图文/卡片消息全支持。**

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-purple)](LICENSE)

Claude Code、Cursor、Cline 等 MCP 兼容客户端即插即用。只需要一个群机器人 Webhook URL。

---

## 功能

| 工具 | 说明 |
|------|------|
| `wecom_send_text` | 发送文本消息（支持 @人） |
| `wecom_send_markdown` | 发送 Markdown 消息（标题/列表/链接/颜色） |
| `wecom_send_news` | 发送图文卡片（最多 8 条） |
| `wecom_send_image` | 发送图片（base64） |
| `wecom_send_template_card` | 发送模板卡片（text_notice / news_notice） |

---

## 安装

```bash
pip install wecom-mcp-server
```

## 配置

1. 企业微信群 → 群设置 → 群机器人 → 添加 → 复制 Webhook URL
2. 设置环境变量：

```bash
export WECOM_WEBHOOK_URL="https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxx"
```

## 使用

### Claude Code

```json
{
  "mcpServers": {
    "wecom": {
      "command": "python",
      "args": ["-m", "wecom_mcp.server"],
      "env": {
        "WECOM_WEBHOOK_URL": "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=xxx"
      }
    }
  }
}
```

然后直接说：

> 帮我发一条企业微信消息，告诉团队今天的部署成功了

AI Agent 就会自动调用 `wecom_send_markdown` 发出去。

### 多条 Webhook（发不同群）

```python
from wecom_mcp import WeComClient

dev_group = WeComClient(webhook_url="https://...key=dev")
ops_group = WeComClient(webhook_url="https://...key=ops")
dev_group.send_markdown("## Dev 环境部署完成")
ops_group.send_text("生产告警: CPU > 90%", mentioned_list=["@all"])
```

---

## 部署 AI Agent 不止需要消息推送

企业微信机器人解决了"通知"问题。但当你把 10+ 个 AI Agent 接入企业微信后，你会遇到：

1. **Agent 发了什么消息？谁发的？** — 没有审计日志
2. **API 调用花了多少钱？** — 没有成本追踪
3. **Agent 误发敏感数据到群里？** — 没有注入检测和脱敏
4. **Agent 挂了没人知道** — 没有心跳监控

→ [**Ahy Governance**](https://github.com/Leo-Ayh-Oday/ahy-governance) — 7 模块、263 测试、Agent 治理平台。

---

MIT License. Made with by [Leo-Ayh-Oday](https://github.com/Leo-Ayh-Oday)
