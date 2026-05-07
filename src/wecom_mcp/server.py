"""WeCom MCP Server — rich messaging for enterprise WeChat groups."""

from __future__ import annotations

import json
import os
from typing import Any

from mcp.server import Server
from mcp.types import Tool, TextContent

from .client import WeComClient

TOOLS = [
    Tool(
        name="wecom_send_text",
        description="Send text message to WeCom group",
        inputSchema={
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "Message text content"},
                "mention_users": {"type": "array", "items": {"type": "string"}, "description": "User IDs to @mention"},
            },
            "required": ["content"],
        },
    ),
    Tool(
        name="wecom_send_markdown",
        description="Send Markdown-formatted message to WeCom group",
        inputSchema={
            "type": "object",
            "properties": {
                "content": {"type": "string", "description": "Markdown content (supports title, list, link, color)"},
            },
            "required": ["content"],
        },
    ),
    Tool(
        name="wecom_send_news",
        description="Send news/article cards to WeCom group (max 8 articles)",
        inputSchema={
            "type": "object",
            "properties": {
                "articles": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "title": {"type": "string"},
                            "description": {"type": "string"},
                            "url": {"type": "string"},
                            "picurl": {"type": "string"},
                        },
                    },
                    "description": "Array of article cards (max 8)",
                },
            },
            "required": ["articles"],
        },
    ),
    Tool(
        name="wecom_send_image",
        description="Send an image to WeCom group via base64",
        inputSchema={
            "type": "object",
            "properties": {
                "base64": {"type": "string", "description": "Base64-encoded image data"},
                "md5": {"type": "string", "description": "MD5 hash of the image"},
            },
            "required": ["base64", "md5"],
        },
    ),
    Tool(
        name="wecom_send_template_card",
        description="Send a rich template card (text_notice or news_notice type)",
        inputSchema={
            "type": "object",
            "properties": {
                "card": {"type": "object", "description": "Template card JSON object"},
            },
            "required": ["card"],
        },
    ),
]

server = Server("wecom-mcp")
_client: WeComClient | None = None


def get_client() -> WeComClient:
    global _client
    if _client is None:
        url = os.environ.get("WECOM_WEBHOOK_URL", "")
        _client = WeComClient(webhook_url=url)
    return _client


@server.list_tools()
async def list_tools() -> list[Tool]:
    return TOOLS


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
    c = get_client()

    match name:
        case "wecom_send_text":
            r = c.send_text(arguments["content"], arguments.get("mention_users"))
        case "wecom_send_markdown":
            r = c.send_markdown(arguments["content"])
        case "wecom_send_news":
            r = c.send_news(arguments["articles"])
        case "wecom_send_image":
            r = c.send_image(arguments["base64"], arguments["md5"])
        case "wecom_send_template_card":
            r = c.send_template_card(arguments["card"])
        case _:
            return [TextContent(type="text", text=f"Unknown tool: {name}")]

    ok = r.get("errcode") == 0
    text = f"{'OK' if ok else 'FAIL'}: {r.get('errmsg', '')}"
    return [TextContent(type="text", text=text)]


async def run():
    from mcp.server.stdio import stdio_server
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


def main():
    import asyncio
    asyncio.run(run())


if __name__ == "__main__":
    main()
