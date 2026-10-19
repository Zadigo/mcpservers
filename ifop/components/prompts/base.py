from datetime import datetime

from fastmcp.prompts import Message, PromptResult, prompt


@prompt
def list_studies(title: str):
    """
    List all IFOP studies that contain a specific title.

    Arguments:
        title (str): The title to search for in the IFOP studies.
    """
    return PromptResult(
        messages=[
            Message(
                f"""
                List all IFOP studies that contain the title '{title}'?

                For each study, please provide the title, authors, and a brief summary by
                explaining the abstract of the study.

                If the prefix is empty, malformed, or produces a very large number of
                matches, explain the issue and summarize the results rather than
                returning an unnecessarily large list.

                Only report studies present in the IFOP database.
                """
            )
        ]
    )


@prompt
def explain_study(title: str, year: int | None = None):
    """
    Explain a specific IFOP study that contains a specific title and was published in a specific year.

    If the year is not provided, the current year will be used as the default.

    Arguments:
        title (str): The title to search for in the IFOP studies.
        year (int | None): The year of the study to search for in the IFOP studies.
    """
    year = year or datetime.now().year

    return PromptResult(
        messages=[
            Message(
                f"""
                Explain the IFOP study that contains the title '{title}' and was published in {year}?

                Provide a detailed explanation of the study, including its objectives, 
                methodology, and key findings.

                Ask the user if they would like additional details or clarifications about the study.

                One possible approach is to link the current study to related studies containing a similar
                topic (title) to provide additional context and insights.

                Additional notes:
                    - Only provide information that is available in the IFOP database.
                    - Only interpret data that is available within the PDF study itself.
                """
            )
        ]
    )
