
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError


def get_page_content(url):
    """
    Opens a website and safely returns its page content.
    Handles HTTP errors, timeouts and browser failures.
    """

    with sync_playwright() as playwright:
        browser = None

        try:
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page()

            response = page.goto(
                url,
                wait_until="domcontentloaded",
                timeout=60000
            )

            status_code = response.status if response else None

            if status_code and status_code >= 400:
                return {
                    "url": url,
                    "title": "",
                    "html": "",
                    "http_status": status_code,
                    "status": "failed",
                    "error": f"Website returned HTTP {status_code}"
                }

            try:
                page.wait_for_load_state(
                    "networkidle",
                    timeout=5000
                )
            except PlaywrightTimeoutError:
                pass

            page.wait_for_timeout(1500)

            return {
                "url": page.url,
                "title": page.title(),
                "html": page.content(),
                "http_status": status_code,
                "status": "success"
            }

        except PlaywrightTimeoutError:
            return {
                "url": url,
                "title": "",
                "html": "",
                "http_status": None,
                "status": "failed",
                "error": "Website navigation timed out"
            }

        except Exception as error:
            return {
                "url": url,
                "title": "",
                "html": "",
                "http_status": None,
                "status": "failed",
                "error": str(error)
            }

        finally:
            if browser:
                browser.close()
