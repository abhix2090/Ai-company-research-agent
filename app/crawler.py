
from urllib.parse import urljoin, urlparse


def find_company_pages(base_url, html_content):
    """
    Finds useful company pages from the homepage.
    """

    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html_content, "html.parser")

    keywords = [
        "about",
        "team",
        "company",
        "contact",
        "pricing",
        "leadership"
    ]

    base_domain = urlparse(base_url).netloc
    found_pages = set()

    for link in soup.find_all("a", href=True):
        page_url = urljoin(base_url, link["href"])
        parsed_url = urlparse(page_url)

        if parsed_url.netloc != base_domain:
            continue

        page_name = (
            link.get_text(" ", strip=True) + " " + parsed_url.path
        ).lower()

        if any(keyword in page_name for keyword in keywords):
            clean_url = parsed_url._replace(
                query="",
                fragment=""
            ).geturl()

            found_pages.add(clean_url)

    return sorted(found_pages)
