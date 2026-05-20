from github import Github
import os
from dotenv import load_dotenv

load_dotenv()

g = Github(
    os.getenv("GITHUB_TOKEN")
)

def analyze_repository(repo_name):

    repo = g.get_repo(repo_name)

    files = repo.get_contents("")

    result = []

    for file in files:

        result.append(file.name)

    return result