import re

url = input("URL: ").strip()

if matchs := re.search(r"^https?://(?:www\.)?twitter\.com/(.+)$", url, re.IGNORECASE):
    print(f"Username:", matchs.group(1))