import asyncio
import logging
from .storage import Storage
from .command_handler import CommandHandler

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class RedisLikeServer:
    def __init__(self, host: str = '127.0.0.1', port: int = 6379):
        self.host = host
        self.port = port
        self.storage = Storage()
        self.command_handler = CommandHandler(self.storage)

    async def handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
        client_addr = writer.get_extra_info('peername')
        logger.info(f"Client connected: {client_addr}")

        try:
            while True:
                data = await reader.read(1024)
                if not data:
                    break

                command = data.decode().strip()
                logger.info(f"Received from {client_addr}: {command}")

                response = await self.command_handler.execute(command)
                logger.info(f"Response to {client_addr}: {response}")

                writer.write(f"{response}\n".encode())
                await writer.drain()

        except asyncio.CancelledError:
            logger.info(f"Client disconnected: {client_addr}")
        except Exception as e:
            logger.error(f"Error handling client {client_addr}: {e}")
        finally:
            writer.close()
            await writer.wait_closed()

    async def run(self):
        server = await asyncio.start_server(
            self.handle_client, self.host, self.port
        )

        addr = server.sockets[0].getsockname()
        logger.info(f"Server started on {addr}")

        async with server:
            await server.serve_forever()


def main():
    server = RedisLikeServer()
    asyncio.run(server.run())


if __name__ == "__main__":
    main()
