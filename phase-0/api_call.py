import json
import requests

username = "anthropics"
url = f"https://api.github.com/orgs/{username}/repos"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.exceptions.HTTPError as e:
    print("Request failed:", e)
    raise SystemExit
except requests.exceptions.Timeout:
    print("The server took too long to respond.")
    raise SystemExit

print("Status code:", response.status_code)
print("Content type:", response.headers["Content-Type"])
print("Requests left this hour:", response.headers["X-RateLimit-Remaining"])

data = response.json()

with open("repos.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)

print(f"\nSaved {len(data)} repos to repos.json\n")

data = sorted(data, key=lambda r: r["stargazers_count"], reverse=True)

for repo in data[:10]:
    print(f"{repo['name']:<35} stars: {repo['stargazers_count']}")