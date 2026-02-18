from flask import Flask, render_template, request
import requests

app = Flask(__name__)   # define app

search_history = []

@app.route("/", methods=["GET", "POST"])
def home():
    user_data = None
    repos = None
    error = None
    languages = None
    total_stars = 0

    if request.method == "POST":
        username = request.form["username"]

        if username not in search_history:
            search_history.insert(0, username)

        user_url = f"https://api.github.com/users/{username}"
        repo_url = f"https://api.github.com/users/{username}/repos"

        user_response = requests.get(user_url)

        if user_response.status_code == 200:
            user_data = user_response.json()

            repo_response = requests.get(repo_url)
            repos = repo_response.json()

            repos = sorted(repos, key=lambda x: x["stargazers_count"], reverse=True)

            total_stars = sum(repo["stargazers_count"] for repo in repos)

            languages = {}
            for repo in repos:
                lang = repo["language"]
                if lang:
                    languages[lang] = languages.get(lang, 0) + 1
        else:
            error = "User not found."

    return render_template(
        "index.html",
        user=user_data,
        repos=repos,
        error=error,
        languages=languages,
        total_stars=total_stars,
        history=search_history[-5:]
    )


if __name__ == "__main__":
    app.run(debug=True)
