from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote_plus
import re

IST = timezone(timedelta(hours=5, minutes=30))
START_MARKER = "<!-- GREETING:start -->"
END_MARKER = "<!-- GREETING:end -->"


def get_greeting(hour: int) -> str:
    """Return a single greeting based on the current hour (24h)."""
    if 5 <= hour < 12:
        return "GOOD MORNING"
    if 12 <= hour < 17:
        return "GOOD AFTERNOON"
    if 17 <= hour < 21:
        return "GOOD EVENING"
    return "GOOD NIGHT"


def main() -> None:
    now_ist = datetime.now(IST)
    greeting = get_greeting(now_ist.hour)
    encoded = quote_plus(greeting)

    readme_path = Path("README.md")
    content = readme_path.read_text(encoding="utf-8")

    replacement = (
        f"{START_MARKER}\n"
        f'<p align="center">\n'
        f'  <img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=700&size=40&duration=3000&pause=800&color=38BDF8&center=true&vCenter=true&width=750&lines={encoded}" alt="{greeting}">\n'
        f"</p>\n"
        f"{END_MARKER}"
    )

    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    updated, count = pattern.subn(replacement, content, count=1)
    if count != 1:
        raise RuntimeError("Greeting markers not found in README.md")

    if updated != content:
        readme_path.write_text(updated, encoding="utf-8")
        print(f"Updated greeting to: {greeting} (IST hour={now_ist.hour})")
    else:
        print(f"Greeting already up to date: {greeting} (IST hour={now_ist.hour})")


if __name__ == "__main__":
    main()
