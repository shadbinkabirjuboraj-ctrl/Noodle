from datetime import datetime
from zoneinfo import ZoneInfo


def format_deadline(deadline):
    if not deadline:
        return "No deadline"

    london_timezone = ZoneInfo("Europe/London")

    deadline_datetime = datetime.fromisoformat(deadline)

    return deadline_datetime.astimezone(
        london_timezone
    ).strftime("%d %B %Y")