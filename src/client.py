import asyncio
import argparse


async def run_client(host: str = '127.0.0.1', port: int = 6379):
    try:
        reader, writer = await asyncio.open_connection(host, port)
        print(f"Connected to server {host}:{port}")
        print("Type commands (GET key, SET key value, TTL key, EXPIRE key seconds)")
        print("Type 'quit' to exit")

        while True:
            command = input("> ").strip()
            if command.lower() == 'quit':
                break

            writer.write(f"{command}\n".encode())
            await writer.drain()

            response = await reader.read(1024)
            print(f"Server: {response.decode().strip()}")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        writer.close()
        await writer.wait_closed()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Redis-like client')
    parser.add_argument('--host', default='127.0.0.1', help='Server host')
    parser.add_argument('--port', type=int, default=6379, help='Server port')

    args = parser.parse_args()
    asyncio.run(run_client(args.host, args.port))
