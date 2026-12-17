from app.crawler import find_company_pages


def test_find_company_pages():

    html = """
    <html>
        <body>
            <a href="/about">About Us</a>
            <a href="/team">Our Team</a>
            <a href="/pricing">Pricing</a>
            <a href="https://example.com/external">External</a>
        </body>
    </html>
    """

    result = find_company_pages(
        "https://testcompany.com",
        html
    )

    assert "https://testcompany.com/about" in result
    assert "https://testcompany.com/team" in result
    assert "https://testcompany.com/pricing" in result
    assert not any("example.com" in url for url in result)