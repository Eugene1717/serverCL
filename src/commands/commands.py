from abc import ABC, abstractmethod
from typing import List, Optional
from ..storage import Storage


class BaseCommand(ABC):
    def __init__(self, storage: Storage):
        self.storage = storage

    @abstractmethod
    async def execute(self, args: List[str]) -> str:
        pass

    def validate_args(self, args: List[str], expected_count: int) -> bool:
        return len(args) == expected_count
