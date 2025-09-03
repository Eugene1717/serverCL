from .command import BaseCommand
from typing import List


class ExpireCommand(BaseCommand):
    async def execute(self, args: List[str]) -> str:
        if not self.validate_args(args, 2):
            return "ERROR: EXPIRE command requires exactly 2 arguments"

        key, ttl_str = args[0], args[1]

        try:
            ttl = int(ttl_str)
            if ttl <= 0:
                return "ERROR: TTL must be positive integer"
        except ValueError:
            return "ERROR: TTL must be integer"

        success = await self.storage.expire(key, ttl)
        return "1" if success else "0"