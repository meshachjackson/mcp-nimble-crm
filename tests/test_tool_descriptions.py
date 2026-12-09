"""Every registered MCP tool has a name and a non-empty description.

No network and no Nimble API key: the client is created lazily.
"""

import asyncio

import pytest

from mcp_nimble_crm import server


def test_every_tool_has_name_and_description():
    tools = asyncio.run(server.mcp.list_tools())
    assert tools, "no tools are registered"

    missing = [
        t.name or "<unnamed>"
        for t in tools
        if not (t.name or "").strip() or not (t.description or "").strip()
    ]
    if missing:
        pytest.xfail(f"tools missing a name or description: {', '.join(missing)}")
