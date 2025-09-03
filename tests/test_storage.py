import pytest
import asyncio
import time


@pytest.mark.asyncio
async def test_storage_set_get(storage):
    # Test basic set and get
    await storage.set("test", "value")
    result = await storage.get("test")
    assert result == "value"


@pytest.mark.asyncio
async def test_storage_get_nonexistent(storage):
    # Test get non-existent key
    result = await storage.get("nonexistent")
    assert result is None


@pytest.mark.asyncio
async def test_storage_ttl_expiry(storage):
    # Test TTL expiration
    await storage.set("temp", "value", ttl=1)

    # Should exist immediately
    result = await storage.get("temp")
    assert result == "value"

    # Should expire after 1 second
    await asyncio.sleep(1.1)
    result = await storage.get("temp")
    assert result is None


@pytest.mark.asyncio
async def test_storage_expire_command(storage):
    # Test expire command
    await storage.set("key", "value")
    success = await storage.expire("key", 1)
    assert success is True

    # Check TTL
    ttl = await storage.ttl("key")
    assert ttl is not None and ttl > 0

    # Test expire non-existent key
    success = await storage.expire("nonexistent", 10)
    assert success is False
