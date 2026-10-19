from typing import Any

import unidecode
from pydantic import BaseModel, Field, field_validator, model_validator


class StudyModel(BaseModel):
    title: str = Field(...)
    slug: str | None = Field(None)
    url: str | None = Field(None)
    date: str | None = Field(None)
    description: str | None = Field(None)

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


class WebStudyModel(BaseModel):
    title: str = Field(...)
    slug: str | None = Field(None)
    url: str | None = Field(None)
    date: str | None = Field(None)
    year: int | None = Field(None)
    abstract: str | None = Field(None)
    pdf_url: str | None = Field(None)
    abstract_title: str | None = Field(None)
    abstract_text: str | None = Field(None)

    @field_validator('pdf_url')
    @classmethod
    def validate_pdf_url(cls, value: str | None):
        if value is not None and not value.endswith("pdf"):
            raise ValueError("pdf_url must end with 'pdf'")
        return value


class PaginatedWebStudyModel(BaseModel):
    items: list[WebStudyModel] = Field(default_factory=list)
    total: int = Field(0)
    limit: int = Field(100, le=100)
    offset: int = Field(0, ge=0)


class WebStudyInfoModel(BaseModel):
    number_of_pages: int = Field(0)
