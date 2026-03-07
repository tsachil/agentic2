import pytest
from unittest.mock import patch
from app.tools_registry import tool_service
import asyncio

@pytest.mark.asyncio
async def test_ssrf_protection_safe_url():
    # Should not be blocked by _is_safe_url
    config = {"url": "https://google.com/api", "method": "GET"}

    with patch("httpx.AsyncClient.get") as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {"status": "ok"}

        result, metadata = await tool_service._execute_api(config, {})

        # It shouldn't return the "not safe" error message
        assert "URL is not safe or points to a private IP" not in result
        mock_get.assert_called_once()

@pytest.mark.asyncio
async def test_ssrf_protection_blocked_urls():
    blocked_urls = [
        "http://localhost:8080/admin",
        "http://127.0.0.1/admin",
        "http://169.254.169.254/latest/meta-data/",
        "http://0.0.0.0:8000/",
        "http://10.0.0.1/internal",
        "http://192.168.1.1/router",
        "file:///etc/passwd",
        "ftp://localhost/test"
    ]

    for url in blocked_urls:
        config = {"url": url, "method": "GET"}

        # httpx shouldn't be called
        with patch("httpx.AsyncClient.get") as mock_get:
            result, metadata = await tool_service._execute_api(config, {})
            assert "URL is not safe or points to a private IP" in result
            mock_get.assert_not_called()

@pytest.mark.asyncio
async def test_is_safe_url_helper():
    assert await tool_service._is_safe_url("https://google.com") is True
    assert await tool_service._is_safe_url("http://github.com/api") is True

    assert await tool_service._is_safe_url("http://localhost") is False
    assert await tool_service._is_safe_url("http://127.0.0.1") is False
    assert await tool_service._is_safe_url("http://169.254.169.254") is False
    assert await tool_service._is_safe_url("file:///etc/passwd") is False
    assert await tool_service._is_safe_url("ftp://example.com") is False
    assert await tool_service._is_safe_url("invalid-url") is False
