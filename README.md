# 🚀 AI-Powered Company Brochure Generator

An AI-powered research pipeline that transforms unstructured website content into professional company brochures using Python and local Large Language Models (LLMs) through Ollama.

## 📌 Project Overview

This project automates company research by scraping websites, intelligently selecting relevant pages, aggregating information, and generating structured business brochures.

LLM inference runs locally through Ollama, eliminating per-token cloud API costs and providing greater control over data privacy.

## ✨ Key Features

- Automated website scraping and content extraction.
- LLM-powered intelligent link filtering.
- Structured output validation using Pydantic.
- Multi-page context aggregation and management.
- Local LLM inference with configurable models.
- Real-time streaming and Markdown generation.
- Zero per-token cloud LLM API costs.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Company Website URL] --> B[Web Scraping]
    B --> C[Text and Link Extraction]
    C --> D[Local LLM Link Filtering]
    D --> E[Pydantic Structured Output]
    E --> F[Multi-page Scraping]
    F --> G[Context Aggregation]
    G --> H[Ollama Local LLM]
    H --> I[Streaming Generation]
    I --> J[Markdown Brochure]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Ollama | Local LLM inference |
| Llama 3.2 | Content analysis and generation |
| BeautifulSoup | HTML parsing |
| Requests | Website data extraction |
| Pydantic | Structured output validation |
| OpenAI SDK | Local LLM integration |
| Markdown | Output generation |

## 🌐 Business Applications

| Industry | Potential Use Case |
|---|---|
| B2B Sales & Marketing | Prospect and company research |
| Finance, VC & Private Equity | Preliminary company screening |
| Management Consulting | Business and market research |
| Competitive Intelligence | Competitor profiling |
| Procurement & Supply Chain | Supplier research |
| Recruitment | Employer and client profiling |

## 📂 Project Structure

```text
ai-company-brochure-generator/
├── brochure_generator.py
├── requirements.txt
├── README.md
├── .gitignore
└── examples/
    └── brochure.md
```

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-company-brochure-generator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up Ollama

Download Ollama from https://ollama.com/download.

```bash
ollama pull llama3.2
```

Start Ollama if it is not already running:

```bash
ollama serve
```

## ▶️ Usage

Configure the company name and URL in `brochure_generator.py`:

```python
generate_brochure(
    "Hugging Face",
    "https://huggingface.co"
)
```

Run the application:

```bash
python brochure_generator.py
```

The generated brochure will be streamed in real time and saved as `brochure.md`.

## 📄 Output Structure

- Company Overview
- Products & Services
- Target Customers
- Company Mission & Culture

## 🧠 Engineering Highlights

- **Intelligent Filtering:** Reduces unnecessary website scraping.
- **Structured Outputs:** Improves LLM response consistency.
- **Context Management:** Controls input size with a 25,000-character limit.
- **Streaming:** Enables real-time response generation.
- **Local Inference:** Eliminates dependency on paid cloud LLM APIs.

## 🔐 Privacy & Cost

- 100% local LLM inference.
- $0 per-token cloud LLM API cost.
- No external cloud LLM API key required.
- Internet access required for website scraping.

## 🤝 Contributions

Contributions, suggestions, and feedback are welcome.

---

⭐ If you find this project useful, consider giving it a star!

**Transforming unstructured web data into meaningful business intelligence through local AI.**
