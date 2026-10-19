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
    title: str = Field(
        ...,
        description="Title of the IFOP study."
    )
    slug: str | None = Field(
        None,
        description="Slug automatically generated from the title if not provided."
    )
    url: str | None = Field(
        None,
        description="URL to the IFOP study."
    )
    date: str | None = Field(
        None,
        description="Date the IFOP study was conducted."
    )
    year: int | None = Field(
        None,
        description="Year of the IFOP study."
    )
    abstract: str | None = Field(
        None,
        description="Abstract of the IFOP study."
    )
    pdf_url: str | None = Field(
        None,
        description="PDF URL of the IFOP study."
    )
    abstract_title: str | None = Field(
        None,
        description="Title of the abstract of the IFOP study."
    )
    abstract_text: str | None = Field(
        None,
        description="Text of the abstract of the IFOP study."
    )

    @field_validator('pdf_url')
    @classmethod
    def validate_pdf_url(cls, value: str | None):
        if value is not None and not value.endswith(("pdf", "pptx", "docx")):
            raise ValueError("pdf_url must end with 'pdf', 'pptx', or 'docx'")
        return value


class PaginatedWebStudyModel(BaseModel):
    items: list[WebStudyModel] = Field(
        default_factory=list,
        description="List of studies."
    )
    total: int = Field(
        0,
        description="Overall total number of studies."
    )
    search_count: int = Field(
        0,
        description="Total number of studies matching the search criteria."
    )
    limit: int = Field(
        100,
        le=100,
        description="Maximum number of studies to return."
    )
    offset: int = Field(
        0,
        ge=0,
        description="Offset to start returning from."
    )


class WebStudyInfoModel(BaseModel):
    number_of_pages: int = Field(
        0,
        description="Total number of pages of IFOP studies."
    )


class ListStudiesModel(BaseModel):
    items: list[dict] = Field(
        default_factory=list,
        description="List of IFOP studies."
    )
    total: int = Field(
        0,
        description="Overall total number of studies."
    )
    limit: int = Field(
        100,
        le=100,
        description="Maximum number of IFOP studies to return."
    )
    offset: int = Field(
        0,
        ge=0,
        description="Offset to start returning from."
    )
