import pytest

from models.base import WebStudyModel


async def test_models(sample_study_model):
    assert sample_study_model is not None


@pytest.mark.parametrize(
    "extension",
    [
        "pdf",
        "pptx",
        "docx"
    ]
)
async def test_pdf_url_validation(extension):
    model = WebStudyModel(
        title="Sample Study",
        slug="sample-study",
        url="https://www.ifopgroup.com/article/sample-study",
        pdf_url=f"https://www.ifopgroup.com/wp-content/uploads/2026/03/sample-study.{extension}",
        date="2026-03-24",
        abstract="This is a sample study abstract."
    )
    assert model.pdf_url.endswith(f".{extension}")
