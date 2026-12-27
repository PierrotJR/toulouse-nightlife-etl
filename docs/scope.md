# Project Scope

## Main Question

Where can people go out in Toulouse in the evening while staying easily accessible by public transport? Different filters will help users match their preferences so they do not miss important events happening in the city.

## Target User

Toulouse residents, families, and groups of friends but especially students without a car who rely on public transport to attend evening events.

## Definition of an "Evening"

Evening activities are defined by the following rules:
- An activity that starts after 18:00 (6:00 PM).
- An activity that starts before 18:00 but ends at 21:30 (9:30 PM) or later.
- Time zone: `Europe/Paris`.
- Any event ending after midnight is attached to the previous day (the start date).
- End of evening window: 04:00 (4:00 AM).

## Key Metrics

The key metrics guiding development are:
- **Evening event count:** total number of events within the evening window, grouped by city neighborhood.
- **Free events:** ability to distinguish free events from paid ones.
- **Accessibility:** being located within 500 m of an active Tisséo stop.
- **Late-night departure frequency:** ensuring users can get back home by public transport once the event ends.
- **Disruptions:** accounting for active perturbations or alerts on the Tisséo network.

## Out of Scope (v1)

The following are intentionally excluded from this project:
- Private events: nightclubs, bars, corporate events, etc.
- Other transport modes such as bikes, cars, ride-hailing, etc.
- Real-time venue crowd levels / attendance.