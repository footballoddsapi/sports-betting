## 1. Resolver

- [x] 1.1 Add a fixture pass to `_map_odds_names` that pairs a left-over odds name with a placed club when every fixture
  with a paired opponent meets that club within 36 hours, repeating until nothing new pairs.
- [x] 1.2 Test a club spelled two ways in a season pairing both spellings, a left-over spelling whose fixtures point at
  two clubs staying unpaired, and a club with no placed spelling still dropped.

## 2. OddsRelay source

- [x] 2.1 Remove `_odds_relay_teams.py`, the `TEAMS` mapping and `_map_team`, and compare outcome names with the
  event's team names.
- [x] 2.2 Update the source tests that relied on the table, and the sources guide.

## 3. Gate

- [x] 3.1 Run formatting, checks, the docs build and the tests on 3.12, 3.13 and 3.14.
