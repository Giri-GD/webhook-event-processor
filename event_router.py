from handlers.push_handler import handle_push
from handlers.pr_handler import handle_pr

def route_event(event_type, payload):

    if event_type == "push":

        handle_push(payload)

    elif event_type == "pull_request":

        handle_pr(payload)

    else:

        print(f"Unhandled event type: {event_type}")
