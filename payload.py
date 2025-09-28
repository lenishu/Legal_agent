# payload.py
import requests
from bs4 import BeautifulSoup
from agent import root_agent  # your AI agent


"File to scrape the data from the website"


# --- Function to fetch website content with headers ---
def fetch_website_content(url: str) -> str:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Connection": "keep-alive",
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        text = " ".join(soup.stripped_strings)
        return text
    except requests.RequestException as e:
        return f"Error fetching website: {e}"


# --- Prepare payload for the AI agent ---
def prepare_payload(url: str) -> dict:
    website_text = fetch_website_content(url)
    if website_text.startswith("Error"):
        return {"error": f"Failed to fetch website content: {website_text}"}

    return {
        "website_url": url,
        "website_text": website_text,
        "instructions": (
            "Analyze the website content and provide a legal review, "
            "compliance check, risk assessment, and recommendations for startup founders."
        )
    }


# --- Main runner ---
if __name__ == "__main__":
    url = input("Enter website URL: ").strip()
    payload = prepare_payload(url)

    if "error" in payload:
        print(payload["error"])
    else:
        print("Sending content to AI agent...")
        response = root_agent.run(payload)  # sends the payload to your orchestrator

        # --- Print the final report ---
        print("\n--- AI Legal Report ---\n")
        print(response.get("final_legal_report", response))
