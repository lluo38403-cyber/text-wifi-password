"""Entry generator: Wi-Fi Password Punchline Sprint.

One line of comedy about Wi-Fi passwords: the password itself is the
punchline, so the joke turns on the login, not on Wi-Fi in general.
The guest types it in, connects fine — and then trusts the name over
the connection. Writes the entry text to /output/entry.txt and prints it.
"""

import os

ENTRY = """Our Wi-Fi password is 'NoInternet' — guests type it in, get connected, and spend the whole evening convinced the router is lying to them."""

LIMIT = 140


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, outside 1-{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
