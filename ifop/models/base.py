from typing import Any

import unidecode
from pydantic import BaseModel, Field, model_validator


class StudyModel(BaseModel):
    title: str = Field(...)
    slug: str | None = Field(None)
    url: str | None = Field(None)
    description: str | None = Field(None)
    date: str | None = Field(None)

    @model_validator(mode='before')
    @classmethod
    def validate(cls, values: dict[str, Any]):
        title = values.get('title')
        slug = values.get('slug')
        if title is not None and slug is None:
            value = unidecode.unidecode(title)
            clean_value = value.lower().replace("'", " ").replace(":", "")
            values['slug'] = clean_value.replace(' ', '-')
        return values
