import requests

response = requests.get("https://api.github.com")

data = response.json()

print("Status Code:", response.status_code)
print("Rate Limit URL:", data["rate_limit_url"])
print("User Search URL:", data["user_search_url"])

import requests

username = "torvalds"  # creator of Linux

response = requests.get(f"https://api.github.com/users/{username}")

data = response.json()

print("Name:", data["name"])
print("Public Repos:", data["public_repos"])
print("Followers:", data["followers"])

