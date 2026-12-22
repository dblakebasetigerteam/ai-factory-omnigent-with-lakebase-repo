"""Request and response models for tasks."""

from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1, max_length=120)
    description: str = Field(default="", max_length=1000)


class Task(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False
