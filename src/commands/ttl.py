from .command import BaseCommand
from typing import List


class TtlCommand(BaseCommand):
    async def execute(self, args: List[str]) -> str:
        if not self.validate_args(args, 1):
            return "ERROR: TTL command requires exactly 1 argument"

        key = args[0]
        result = await self.storage.ttl(key)

        if result is None:
            return "-2"  # Key doesn't exist
        elif result == -1:
            return "-1"  # Key exists without TTL
        else:
            return str(result)
