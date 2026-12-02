import html
import random
import re
from pathlib import Path

START_MARKER = "<!--STARTS_HERE_QUOTE_README-->"
END_MARKER = "<!--ENDS_HERE_QUOTE_README-->"

TECH_FACTS = [
    "The first computer bug was an actual moth found trapped inside a Harvard Mark II relay in 1947.",
    "Python was named after the British comedy group Monty Python, not the snake.",
    "Java was originally called Oak, after an oak tree outside James Gosling's office, before being renamed after Java coffee.",
    "Git was created by Linus Torvalds in 2005 in just about two weeks to manage Linux kernel development.",
    "The Firefox logo is actually a red panda, not a fox.",
    "Over 90% of the world's supercomputers and most cloud servers run on Linux.",
    "The first domain name ever registered was Symbolics.com on March 15, 1985.",
    "NASA's Apollo 11 guidance computer had roughly 72 KB of read-only memory and 4 KB of RAM.",
    "The QWERTY keyboard layout was designed in the 1870s to prevent mechanical typewriter arms from jamming.",
    "Email existed before the World Wide Web—Ray Tomlinson sent the first networked email in 1971 and introduced the @ symbol.",
    "Ada Lovelace wrote the first algorithm intended for a machine in 1843 for Charles Babbage's Analytical Engine.",
    "The first computer mouse, invented by Douglas Engelbart in 1964, had a wooden shell and two metal wheels.",
    "HTTP status code 418 is officially defined as 'I'm a teapot' from an April Fools' RFC in 1998.",
    "The first 1 GB hard drive, the IBM 3380 released in 1980, weighed about 550 pounds (250 kg) and cost $40,000.",
    "In 1999, PayPal was voted one of the 10 worst business ideas of the year before becoming a global payments giant.",
    "TypeScript was developed inside Microsoft and first made public in 2012 after two years of internal work.",
    "SQL was originally developed at IBM in the 1970s under the name SEQUEL (Structured English Query Language).",
    "The first website ever published went live at CERN on August 6, 1991, created by Tim Berners-Lee.",
    "A single Google search uses computing power across thousands of servers in milliseconds to rank billions of pages.",
    "UNIX timestamps count the number of seconds elapsed since January 1, 1970 (00:00:00 UTC), known as the Unix epoch.",
    "The term 'artificial intelligence' was coined at the Dartmouth Conference in 1956 by John McCarthy.",
    "CAPTCHA stands for 'Completely Automated Public Turing test to tell Computers and Humans Apart.'",
    "The Linux mascot, Tux the penguin, was designed by Larry Ewing in 1996 after Linus Torvalds was nibbled by a penguin.",
    "JavaScript was created by Brendan Eich in just 10 days in May 1995 while working at Netscape.",
    "UTF-8 was designed by Ken Thompson and Rob Pike on a placemat at a New Jersey diner in 1992.",
    "The first webcam was set up at Cambridge University in 1991 just to monitor whether the Trojan Room coffee pot was full.",
    "The original name of the Windows operating system before release in 1985 was 'Interface Manager.'",
    "Around 50% of all Wikipedia vandalism is caught by a single automated bot program with over 90% accuracy.",
    "A single bit flip from cosmic radiation can cause silent hardware errors, which is why servers use ECC memory.",
    "The PNG image format was created in 1995 as a patent-free replacement for GIF after Unisys enforced LZW patents.",
    "In C and C++, array indexing starts at 0 because an index originally represented a memory offset from the base pointer.",
    "The first electronic digital computer, ENIAC, weighed 27 tons and used nearly 18,000 vacuum tubes.",
    "MongoDB gets its name from the word 'humongous,' reflecting its design for storing large-scale data.",
    "Docker containers share the host OS kernel instead of booting a full guest OS, making them far lighter than traditional VMs.",
    "Bluetooth is named after Harald 'Bluetooth' Gormsson, a 10th-century Danish king who united tribes across Scandinavia.",
    "JSON (JavaScript Object Notation) was popularized by Douglas Crockford in the early 2000s as a lightweight alternative to XML.",
    "The '404 Not Found' error code uses 4 for client error, 0 for general syntax/routing, and 4 for the specific missing resource.",
    "In 1979, the first commercial microprocessor hard disk at 5 MB cost thousands of dollars—today a microSD card holds 1 TB+.",
    "Machine learning models like random forests combine hundreds of decision trees to reduce overfitting and improve accuracy.",
    "Stack Overflow launched in 2008, built by Jeff Atwood and Joel Spolsky to replace paywalled developer Q&A forums.",
]


def get_new_fact(current_fact: str) -> str:
    """Pick a random tech fun fact that differs from the current one."""
    choices = [fact for fact in TECH_FACTS if fact != current_fact]
    return random.choice(choices or TECH_FACTS)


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
        print(f"Updated tech fun fact to: {new_fact}")
    else:
        print("Tech fun fact unchanged.")


if __name__ == "__main__":
    main()
