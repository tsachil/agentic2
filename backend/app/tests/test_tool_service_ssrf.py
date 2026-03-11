import pytest
from app.tools_registry import ToolService

@pytest.mark.asyncio
async def test_ssrf_protection():
    service = ToolService()
    config = {"url": "http://127.0.0.1/admin", "method": "GET"}
    result, meta = await service._execute_api(config, {})
    assert "Error calling API tool" in result or "unsafe" in result.lower() or "blocked" in result.lower()

    config = {"url": "http://localhost/admin", "method": "GET"}
    result, meta = await service._execute_api(config, {})
    assert "Error calling API tool" in result or "unsafe" in result.lower() or "blocked" in result.lower()
