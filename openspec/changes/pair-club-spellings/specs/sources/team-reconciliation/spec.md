## ADDED Requirements

### Requirement: Second spellings paired by fixture

After the roster pairing, `resolve_odds` SHALL pair an odds name left over with a statistics club another odds name
already paired with, when the odds rows of that name whose opponent is paired meet, in the statistics, that club alone,
on the same side and within 36 hours, in the same league, division and year. A name whose fixtures meet no club or two
MUST stay unpaired.

#### Scenario: A club spelled two ways in a season

- **GIVEN** statistics naming `QPR` at home to `Watford` and away at `Watford`, and odds naming the club
  `Queens Park Rangers` in the first match and `QPR` in the second
- **WHEN** a caller calls `resolve_odds(stats, odds)`
- **THEN** both odds rows are returned, each naming `QPR`

#### Scenario: Fixtures that point at two clubs

- **GIVEN** statistics where `Dundee` and `Dundee United` both meet `Celtic`, and odds naming the home side of both
  matches `Dundee Ftbl`
- **WHEN** a caller calls `resolve_odds(stats, odds)`
- **THEN** neither odds row of that name is returned

#### Scenario: No spelling of a club placed

- **GIVEN** odds that call `Manchester United` by the name `Utd of Manchester` in every match
- **WHEN** a caller resolves them against statistics naming `Man United`
- **THEN** no returned row has the home team `Man United`
