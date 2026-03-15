def handle_push(payload):

    repo = payload["repository"]["name"]

    commits = payload["commits"]

    print(f"Push event received for repo: {repo}")

    for commit in commits:

        print("Commit message:", commit["message"])
