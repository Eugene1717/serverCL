from .command import BaseCommand
from typing import List, Optional


class SetCommand(BaseCommand):
    async def execute(self, args: List[str]) -> str:
        if len(args) < 2:
            return "ERROR: SET command requires at least 2 arguments"

        key, value = args[0], args[1]
        ttl = None

        # Обработка опций типа EX (ttl)
        if len(args) > 2:
            if len(args) != 4 or args[2].upper() != "EX":
                return "ERROR: Invalid arguments format. Use: SET key value [EX seconds]"

            try:
                ttl = int(args[3])
                if ttl <= 0:
                    return "ERROR: TTL must be positive integer"
            except ValueError:
                return "ERROR: TTL must be integer"

        success = await self.storage.set(key, value, ttl)
        return "OK" if success else "ERROR"
