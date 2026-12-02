import html
import json
import random
import re
import urllib.request
from pathlib import Path

START_MARKER = "<!--STARTS_HERE_QUOTE_README-->"
END_MARKER = "<!--ENDS_HERE_QUOTE_README-->"

API_URL = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"

FALLBACK_FACTS = [
    "The first computer bug was an actual moth found trapped inside a Harvard Mark II relay in 1947.",
    "The Firefox logo is actually a red panda, not a fox.",
    "Python was named after the British comedy group Monty Python, not the snake.",
    "The first domain name ever registered was Symbolics.com on March 15, 1985.",
    "NASA's Apollo 11 guidance computer had less processing power than a modern USB-C charger.",
    "The QWERTY keyboard layout was originally designed to prevent mechanical typewriter jams.",
    "Email existed before the World Wide Web—Ray Tomlinson sent the first networked email in 1971.",
    "Over 90% of the world's supercomputers run on Linux.",
]


def fetch_api_fact() -> str | None:
    """Fetch a random fun fact from uselessfacts.jsph.pl."""
    req = urllib.request.Request(
        API_URL,
        headers={"User-Agent": "shayan-codes-405-readme-updater/1.0"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    text = (data.get("text") or "").strip()
    return " ".join(text.split()) if text else None


def get_new_fact(current_fact: str) -> str:
    """Return a fun fact guaranteed to differ from current_fact."""
    for _ in range(3):
        try:
            fact = fetch_api_fact()
            if fact and fact != current_fact:
                return fact
        except Exception:
            break

    choices = [f for f in FALLBACK_FACTS if f != current_fact]
    return random.choice(choices or FALLBACK_FACTS)


def main() -> None:
    readme_path = Path("README.md")
    content = readme_path.read_text(encoding="utf-8")

    pattern = re.compile(
        rf"{re.escape(START_MARKER)}(.*?){re.escape(END_MARKER)}",
        re.DOTALL,
    )
    match = pattern.search(content)
    if not match:
        raise RuntimeError("Fun fact markers not found in README.md")

    current_raw = re.sub(r"<[^>]+>", "", match.group(1)).strip().strip("❝❞")
    new_fact = html.escape(get_new_fact(current_raw), quote=False)

    replacement = f"{START_MARKER}\n<i>❝{new_fact}❞</i>\n{END_MARKER}"
    updated = pattern.sub(replacement, content, count=1)

    if updated != content:
        readme_path.write_text(updated, encoding="utf-8")
        print(f"Updated fun fact to: {new_fact}")
    else:
        print("Fun fact unchanged.")


if __name__ == "__main__":
    main()
