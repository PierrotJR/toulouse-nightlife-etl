# OpenAgenda Dataset Evaluation

## Context

This audit evaluates the public OpenAgenda dataset (`evenements-publics-openagenda` on Opendatasoft) as a source for the Toulouse nightlife ETL pipeline.

## Methodology

Two samples of 50 Toulouse events (`location_city="Toulouse"`) were audited using `scripts/evaluate_opendata.py` and the evening scope rules defined in `docs/scope.md` (`18:00–04:00` or ending at `21:30` or later, in `Europe/Paris` time):

- **Upcoming sample (`firstdate_begin >= 2026-12-27`, `ASC`):** evaluates short-term local coverage and daytime noise.
- **Far-future sample (`firstdate_begin DESC`):** evaluates long-term ticketing and major venue coverage.

## Data Quality Audit (50 Upcoming Toulouse Events)

- **Sample size:** 50 records
- **Missing values on critical fields:**
  - `uid`: 0/50
  - `title_fr`: 0/50
  - `firstdate_begin`: 0/50
  - `lastdate_end`: 0/50
  - `location_coordinates`: 0/50
- **Duplicates:** 0 duplicate UIDs (50/50 unique)
- **Evening events matching time rules:** 5/50 (10%)
- **Real nightlife/cultural evening events:** 4/50 (8%) — 1 false positive was an evening association training session (`Vie associative`).

## Source Agendas & Keywords

### Relevant agendas (keep)

- `Shotgun`
- `Seeticket`
- `Zénith Toulouse Métropole`
- `Espace Roguet`
- `Festival Occitania`
- `COMDT`
- `Conservatoire à rayonnement régional de Toulouse`
- `Musée des Augustins` (for late-night workshops/visits)
- `Label "Comme à la maison" en Haute-Garonne`

### Noisy agendas (exclude)

- `Collectes de don du sang`
- `France Stage Permis, stages de récupération de points et sécurité routière`
- `Vie associative`
- `Mes événements France Travail`
- `Archives Municipales`
- `Haute-Garonne, Solidarités`

### Useful keywords for future filtering

`concert`, `soirée`, `DJ`, `festival`, `spectacle`, `théâtre`, `vernissage`, `stand-up`, `jam`, `musique`

## Technical Observations

- **Timestamps:** `firstdate_begin` and `firstdate_end` are provided in UTC (`+00:00`) and convert cleanly to `Europe/Paris`.
- **Multi-day events:** `lastdate_end` spans the entire duration of multi-day exhibitions or festivals, which can cause daytime events to pass the evening filter. The production transform step should use `firstdate_end` or parse the `timings` JSON array to split multi-day events into individual sessions.
- **Volume and pagination:** Because daytime institutional events dominate the top 50 upcoming records, the production extractor must paginate over a rolling window (e.g., next 14 to 30 days) rather than fetching a fixed small limit.

## Decision: GO (with filtering)

**Status:** GO

**Justification:** OpenAgenda provides complete, duplicate-free geospatial and temporal data (0% missing values on critical fields) and includes major Toulouse nightlife and ticketing sources (`Shotgun`, `Seeticket`, `Zénith`). Although raw upcoming results contain heavy daytime noise (only 8% real evening events in an unfiltered 50-record sample), combining time-window filtering (`src/transform/evening_rules.py`), agenda exclusion lists, and paginated extraction over a rolling window makes it a reliable replacement for the deprecated Toulouse Métropole dataset.