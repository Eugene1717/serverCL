import pytest
import asyncio
from src.storage import Storage

@pytest.fixture
async def storage():
    return Storage()

@pytest.fixture
async def command_handler(storage):
    from src.command_handler import CommandHandler
    return CommandHandler(storage)
