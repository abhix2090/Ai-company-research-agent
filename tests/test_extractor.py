from app.extractor import clean_html


def test_clean_html_removes_unwanted_tags():

    html = """
    <html>
        <head>
            <style>body { color: red; }</style>
        </head>
        <body>
            <nav>Navigation Menu</nav>
            <h1>Postman</h1>
            <p>API development platform</p>
            <script>alert('test')</script>
            <footer>Footer content</footer>
        </body>
    </html>
    """

    result = clean_html(html)

    assert "Postman" in result
    assert "API development platform" in result
    assert "Navigation Menu" not in result
    assert "Footer content" not in result
    assert "alert" not in result