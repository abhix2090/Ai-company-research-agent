
from bs4 import BeautifulSoup


def clean_html(html_content):
    """
    Removes unnecessary HTML elements
    and returns readable website text.
    """

    soup = BeautifulSoup(html_content, "html.parser")

    # Remove elements that do not contain useful text.
    unwanted_tags = [
        "script",
        "style",
        "svg",
        "noscript",
        "iframe",
        "nav",
        "footer"
    ]

    for tag in soup.find_all(unwanted_tags):
        tag.decompose()

    # Get readable text from the remaining HTML.
    page_text = soup.get_text(separator=" ", strip=True)

    return page_text
