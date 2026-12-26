"""Request and response models for tasks."""

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=120)]
    description: str = Field(default="", max_length=1000)


class Task(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False
