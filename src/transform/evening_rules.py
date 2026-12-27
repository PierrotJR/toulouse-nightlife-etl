from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

PARIS_TIMEZONE = ZoneInfo("Europe/Paris")
EVENING_START = time(18, 0)
MIN_END_EVENING = time(21, 30)
EVENING_STOP = time(4, 0)


def parse_paris_dt(raw_value: str) -> datetime:
    """Parse an ISO timestamp and convert it to Europe/Paris time."""
    return datetime.fromisoformat(raw_value).astimezone(PARIS_TIMEZONE)


def get_evening_date(start_dt: datetime) -> date:
    """Link events starting between 00:00 and 04:00 to the previous day."""
    if start_dt.time() < EVENING_STOP:
        return start_dt.date() - timedelta(days=1)
    return start_dt.date()


def is_evening_event(record: dict) -> bool:
    """Return True if the event matches the evening scope in docs/scope.md."""
    raw_start = record.get("firstdate_begin")
    raw_end = record.get("firstdate_end")
    if not raw_start or not raw_end:
        return False

    start_dt = parse_paris_dt(raw_start)
    end_dt = parse_paris_dt(raw_end)
    start_time = start_dt.time()

    # Event starts between 18:00 and 04:00
    if start_time >= EVENING_START or start_time < EVENING_STOP:
        return True

    # Event starts before 18:00 and ends at 21:30 or later
    threshold_dt = datetime.combine(
        start_dt.date(), MIN_END_EVENING, tzinfo=PARIS_TIMEZONE
    )
    return end_dt >= threshold_dt