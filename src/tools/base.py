from abc import ABC, abstractmethod
from pydantic import BaseModel
from typing import Any


class BaseTool(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    async def execute(self, input_data: BaseModel) -> BaseModel:
        pass

    @abstractmethod
    async def validate_input(self, input_data: dict) -> BaseModel:
        pass

    async def __call__(self, input_data: BaseModel) -> BaseModel:
        return await self.execute(input_data)
