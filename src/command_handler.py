from typing import Dict, List
from .storage import Storage
from .commands import GetCommand, SetCommand, TtlCommand, ExpireCommand


class CommandHandler:
    def __init__(self, storage: Storage):
        self.storage = storage
        self.commands: Dict[str, any] = {
            'GET': GetCommand(storage),
            'SET': SetCommand(storage),
            'TTL': TtlCommand(storage),
            'EXPIRE': ExpireCommand(storage)
        }

    async def execute(self, command_line: str) -> str:
        try:
            parts = command_line.strip().split()
            if not parts:
                return "ERROR: Empty command"

            command_name = parts[0].upper()
            args = parts[1:]

            if command_name not in self.commands:
                return f"ERROR: Unknown command '{command_name}'"

            command = self.commands[command_name]
            return await command.execute(args)

        except Exception as e:
            return f"ERROR: {str(e)}"
