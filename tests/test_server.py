import pytest
import asyncio
from src.server import RedisLikeServer


@pytest.mark.asyncio
async def test_server_connection():
    server = RedisLikeServer('127.0.0.1', 6380)

    # Start server in background
    server_task = asyncio.create_task(server.run())
    await asyncio.sleep(0.1)  # Give server time to start

    try:
        # Test connection
        reader, writer = await asyncio.open_connection('127.0.0.1', 6380)

        # Test basic command
        writer.write(b"SET testkey testvalue\n")
        await writer.drain()

        response = await reader.read(1024)
        assert b"OK" in response

        writer.close()
        await writer.wait_closed()

    finally:
        server_task.cancel()
        try:
            await server_task
        except asyncio.CancelledError:
            pass
