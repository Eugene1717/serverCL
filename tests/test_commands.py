import pytest
import asyncio


@pytest.mark.asyncio
async def test_get_command(command_handler):
    # Test GET with non-existent key
    response = await command_handler.execute("GET nonexistent")
    assert response == "NIL"

    # Test GET with existing key
    await command_handler.execute("SET testkey testvalue")
    response = await command_handler.execute("GET testkey")
    assert response == "testvalue"


@pytest.mark.asyncio
async def test_set_command(command_handler):
    # Test basic SET
    response = await command_handler.execute("SET key value")
    assert response == "OK"

    # Test SET with TTL
    response = await command_handler.execute("SET tempkey tempvalue EX 2")
    assert response == "OK"

    # Verify value exists
    response = await command_handler.execute("GET tempkey")
    assert response == "tempvalue"

    # Test invalid SET commands
    response = await command_handler.execute("SET key")
    assert "ERROR" in response

    response = await command_handler.execute("SET key value INVALID")
    assert "ERROR" in response


@pytest.mark.asyncio
async def test_ttl_command(command_handler):
    # Test TTL for non-existent key
    response = await command_handler.execute("TTL nonexistent")
    assert response == "-2"

    # Test TTL for key without TTL
    await command_handler.execute("SET key value")
    response = await command_handler.execute("TTL key")
    assert response == "-1"

    # Test TTL for key with TTL
    await command_handler.execute("SET tempkey tempvalue EX 10")
    response = await command_handler.execute("TTL tempkey")
    ttl = int(response)
    assert 9 <= ttl <= 10


@pytest.mark.asyncio
async def test_expire_command(command_handler):
    # Test EXPIRE for existing key
    await command_handler.execute("SET key value")
    response = await command_handler.execute("EXPIRE key 5")
    assert response == "1"

    # Test EXPIRE for non-existent key
    response = await command_handler.execute("EXPIRE nonexistent 5")
    assert response == "0"

    # Test invalid EXPIRE commands
    response = await command_handler.execute("EXPIRE key")
    assert "ERROR" in response

    response = await command_handler.execute("EXPIRE key invalid")
    assert "ERROR" in response
