from typing import List
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from openai import OpenAI
from pydantic import BaseModel

OLLAMA_BASE_URL = "http://localhost:11434/v1"
MODEL_NAME = "llama3.2"  # Replace with your local Ollama model

client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}


class RelevantLink(BaseModel):
    type: str
    url: str


class LinkSelection(BaseModel):
    links: List[RelevantLink]


class Website:
    def __init__(self, url: str):
        self.url = url
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")

        self.title = (
            soup.title.string.strip()
            if soup.title and soup.title.string
            else "No title found"
        )

        if soup.body:
            for irrelevant in soup.body(["script", "style", "img", "input", "svg"]):
                irrelevant.decompose()
            self.text = soup.body.get_text(separator="\n", strip=True)
        else:
            self.text = ""

        raw_links = [
            link.get("href") for link in soup.find_all("a") if link.get("href")
        ]
        self.links = list({urljoin(url, href) for href in raw_links})

    def get_contents(self) -> str:
        return f"Webpage Title:\n{self.title}\nWebpage Contents:\n{self.text}\n\n"


def get_relevant_links(website: Website) -> LinkSelection:
    system_prompt = (
        "Select only links relevant to building a company brochure "
        "(About, Company, Products, Services, Customers, Careers). "
        "Exclude Terms, Privacy, Login, social links, and mailto links."
    )
    user_prompt = (
        f"Links on {website.url}:\n" + "\n".join(website.links)
    )
    response = client.beta.chat.completions.parse(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        response_format=LinkSelection,
    )
    return response.choices[0].message.parsed


def gather_company_context(url: str) -> str:
    landing_page = Website(url)
    result = f"Landing Page:\n{landing_page.get_contents()}"

    selected = get_relevant_links(landing_page)
    for link in selected.links:
        try:
            subpage = Website(link.url)
            result += f"\n\n{link.type.upper()} PAGE ({link.url}):\n{subpage.get_contents()}"
        except Exception as e:
            print(f"Skipping {link.url}: {e}")

    return result[:25_000]


def generate_brochure(
    company_name: str, url: str, save_path: str = "brochure.md"
) -> str:
    context = gather_company_context(url)
    system_prompt = (
        "Create a clear, structured sales brochure in Markdown covering "
        "Overview, Products/Services, Target Customers, and Mission/Culture "
        "based strictly on the provided context."
    )
    user_prompt = (
        f"Company Name: {company_name}\n"
        f"Context:\n{context}"
    )

    stream = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        stream=True,
    )

    chunks = []
    for chunk in stream:
        delta = chunk.choices[0].delta.content or ""
        print(delta, end="", flush=True)
        chunks.append(delta)

    output = "".join(chunks)
    with open(save_path, "w", encoding="utf-8") as f:
        f.write(output)
    return output


if __name__ == "__main__":
    generate_brochure("Hugging Face", "https://huggingface.co")
