from pydantic import BaseModel


class Recipe(BaseModel):
    id: int
    name: str
    done: bool = False
    category: str | None = None
