"""Download the data the ramp-up uses into the folder data/.

The Codespace runs this once when it is created. You can run it again at any time:

    python get_data.py

The data is not kept in Git (see .gitignore). It belongs to its sources and has its own licences,
and the course never commits data to a repository. Anyone can get the same files by running this script.
"""
import os
import sys
import urllib.request

# The course hub. Change it here if the hub moves.
HUB = os.environ.get("HUB", "https://speechfoundry.pages.dev")

FILES = [
    # (file name, where it comes from, what it is and its licence)
    (
        "probe-polish.csv",
        HUB + "/ramp-up/probe-polish.csv",
        "299 Polish words, 336 pronunciations from Wiktionary (CC BY-SA 4.0); each row links its entry",
    ),
    (
        "probe-spanish.csv",
        HUB + "/ramp-up/probe-spanish.csv",
        "222 Spanish words, 600 pronunciations from Wiktionary (CC BY-SA 4.0); each row links its entry",
    ),
    (
        "probe-turkish.csv",
        HUB + "/ramp-up/probe-turkish.csv",
        "175 Turkish words, 197 pronunciations from Wiktionary (CC BY-SA 4.0); each row links its entry",
    ),
    (
        "probe-german.csv",
        HUB + "/ramp-up/probe-german.csv",
        "192 German words, 266 pronunciations from Wiktionary (CC BY-SA 4.0); each row links its entry",
    ),
    (
        "pan-tadeusz.txt",
        "https://wolnelektury.pl/media/book/txt/pan-tadeusz.txt",
        "Adam Mickiewicz, Pan Tadeusz, from Wolne Lektury; the text is in the public domain",
    ),
]


def main():
    os.makedirs("data", exist_ok=True)
    failed = 0
    for name, url, what in FILES:
        target = os.path.join("data", name)
        request = urllib.request.Request(url, headers={"User-Agent": "lel-ramp-up-starter"})
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                content = response.read()
        except OSError as error:
            print(f"could not download {name} from {url}: {error}", file=sys.stderr)
            failed += 1
            continue
        with open(target, "wb") as f:
            f.write(content)
        print(f"{target}: {len(content):,} bytes. {what}.")
    if failed:
        print("Some files are missing. Check your connection and run: python get_data.py", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
