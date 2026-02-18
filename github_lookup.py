import requests

username = input("Enter a GitHub username: ")

url = f"https://api.github.com/users/{username}"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print("\n--- GitHub Profile Info ---")
    print("Name:", data.get("name"))
    print("Bio:", data.get("bio"))
    print("Public Repos:", data.get("public_repos"))
    print("Followers:", data.get("followers"))
    print("Following:", data.get("following"))

else:
    print("User not found.")
