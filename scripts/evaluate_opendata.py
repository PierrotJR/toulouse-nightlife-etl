import httpx
from src.transform.evening_rules import (
    get_evening_date,
    is_evening_event,
    parse_paris_dt
)

URL = (
    "https://public.opendatasoft.com/api/explore/v2.1/catalog/datasets/"
    "evenements-publics-openagenda/records"
)

def evaluate_openagenda() -> None:
    """Audit a sample of 50 Toulouse events from OpenAgenda"""
    # Search of 50 next events 
    params = {
        "limit": 100,
        "where": 'location_city="Toulouse" AND firstdate_begin >= "2026-12-27"',
        "order_by": "firstdate_begin ASC",
    }
    response = httpx.get(URL, params=params, timeout=15.0)
    response.raise_for_status()
    records = response.json().get("results", [])

    total = len(records)
    print(f"Sample size: {total}")

    # Check missing fields required for storage and filtering
    critical_fields = ["uid", "title_fr", "firstdate_begin", "lastdate_end", "location_coordinates"]
    print("\nMissing values:")
    for field in critical_fields:
        missing = sum(1 for r in records if not r.get(field))
        print(f"- {field}: {missing}/{total}")

    # Check duplicate records based on unique id from OpenAgenda
    uids = [r.get("uid") for r in records if r.get("uid")]
    print(f"\nUnique UIDs: {len(set(uids))}/{len(uids)}")

    # Identify night events of day events 
    agendas = sorted({str(r.get("originagenda_title")) for r in records if r.get("originagenda_title")})
    print(f"\nSource agendas ({len(agendas)}):")
    for agenda in agendas[:15]:
        print(f"- {agenda}")

    # Filter with rules defined inside docs/scope.md
    evening_events = [r for r in records if is_evening_event(r)]
    print(f"\nEvening events: {len(evening_events)}/{total}")
    for event in evening_events[:15]:
        start_dt = parse_paris_dt(event["firstdate_begin"])
        print(
            f"- [{get_evening_date(start_dt)}] {event.get('title_fr')} "
            f"({event.get('originagenda_title')})"
        )

if __name__ == "__main__":
    evaluate_openagenda()