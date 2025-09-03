from .command import BaseCommand
from typing import List


class GetCommand(BaseCommand):
    async def execute(self, args: List[str]) -> str:
        if not self.validate_args(args, 1):
            return "ERROR: GET command requires exactly 1 argument"

        key = args[0]
        value = await self.storage.get(key)

        if value is None:
            return "NIL"
        return value
