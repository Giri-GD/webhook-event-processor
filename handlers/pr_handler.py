def handle_pr(payload):

    repo = payload["repository"]["name"]

    pr_title = payload["pull_request"]["title"]

    author = payload["pull_request"]["user"]["login"]

    print(f"PR opened in {repo}")

    print("Title:", pr_title)

    print("Author:", author)
