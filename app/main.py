
import json
import os
import csv

from app.browser import get_page_content
from app.extractor import clean_html
from app.crawler import find_company_pages
from app.llm import extract_company_data


DOMAINS = [
    "https://www.postman.com",
    "https://supabase.com",
    "https://vapi.ai"
]


def save_json(filename, data):
    """Save data into the output folder."""

    os.makedirs("output", exist_ok=True)

    with open(
        f"output/{filename}",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

def save_csv(filename, data):
    """Save company research results into a CSV file."""

    os.makedirs("output", exist_ok=True)

    fieldnames = [
        "domain",
        "company_overview",
        "target_audience",
        "contact_emails",
        "leadership",
        "confidence_score",
        "status",
        "sources",
        "errors"
    ]

    with open(
        f"output/{filename}",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for item in data:
            row = item.copy()

            for key in [
                "target_audience",
                "contact_emails",
                "leadership",
                "sources",
                "errors"
            ]:
                row[key] = json.dumps(
                    row.get(key, []),
                    ensure_ascii=False
                )

            writer.writerow(row)


def research_company(url):
    """Crawl a company website and extract its information."""

    domain = url.replace("https://", "").replace("http://", "").split("/")[0]

    print("\n" + "=" * 45)
    print("Starting research:", domain)
    print("=" * 45)

    result = get_page_content(url)

    if result["status"] != "success":
        raise Exception(
            result.get("error", "Homepage could not be accessed")
        )

    company_data = []

    # Collect homepage content
    company_data.append({
        "url": result["url"],
        "title": result["title"],
        "content": clean_html(result["html"])
    })

    # Discover relevant company pages
    company_pages = find_company_pages(
        result["url"],
        result["html"]
    )

    print("\nDiscovered company pages:", len(company_pages))

    # Visit discovered pages
    for page_url in company_pages:

        print("\nVisiting:", page_url)

        page_result = get_page_content(page_url)

        if page_result["status"] == "success":

            page_text = clean_html(page_result["html"])

            company_data.append({
                "url": page_result["url"],
                "title": page_result["title"],
                "content": page_text
            })

            print("Success:", page_result["title"])

        else:
            print("Failed:", page_url)

    print("\nTotal pages collected:", len(company_data))

    # Save raw website content
    return {
        "domain": domain,
        "pages": company_data
    }


def main():

    all_results = []
    all_raw_pages = []

    for url in DOMAINS:

        domain = url.replace("https://", "").replace("http://", "").split("/")[0]

        try:
            crawled_data = research_company(url)

            all_raw_pages.append(crawled_data)

            print("\nSending website content to Groq...")

            company_result = extract_company_data(
                domain,
                crawled_data["pages"]
            )

            final_data = company_result.model_dump(mode="json")

            all_results.append(final_data)

            print("\nResearch completed:", domain)
            print("Contact emails:", len(final_data["contact_emails"]))
            print("Leadership members:", len(final_data["leadership"]))
            print("Confidence score:", final_data["confidence_score"])

        except Exception as error:

            print("\nResearch failed:", domain)
            print("Reason:", str(error))

            all_results.append({
                "domain": domain,
                "company_overview": "",
                "target_audience": [],
                "contact_emails": [],
                "leadership": [],
                "confidence_score": 0.0,
                "sources": [],
                "status": "failed",
                "errors": [str(error)]
            })

    # Save all company research
    save_json(
        "company_research.json",
        all_results
    )

    save_csv(
    "company_research.csv",
    all_results
)

    # Save raw website content
    save_json(
        "raw_pages.json",
        all_raw_pages
    )

    print("\n" + "=" * 45)
    print("FINAL RESEARCH SUMMARY")
    print("=" * 45)

    successful = sum(
        1 for item in all_results
        if item["status"] == "success"
    )

    print("Total companies:", len(DOMAINS))
    print("Successful:", successful)
    print("Failed:", len(DOMAINS) - successful)

    print("\nSaved: output/company_research.json")
    print("Saved: output/company_research.csv")
    print("Saved: output/raw_pages.json")


if __name__ == "__main__":
    main()
