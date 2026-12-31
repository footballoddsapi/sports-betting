# Proposal

## Why

Some feeds spell one club two or three ways in a season, depending on the bookmaker that listed the match first, and
`resolve_odds` pairs one odds name with one statistics name, so the second spelling loses its matches (#205). The
OddsRelay archive does this (#142, #190), and its source works around it with a 273-line table that renames clubs to the
football-data.co.uk spellings. The table serves one pairing only, needs a new entry for every new spelling, and repeats
what the resolver and `aliases` are for.

## What Changes

- `resolve_odds` pairs an odds name the roster pairing left over with a club it already placed, when every fixture of
  that name with a paired opponent meets the same club in the statistics, on the same side, within 36 hours.
- A club none of whose spellings pairs is still dropped, and still needs an alias.
- `OddsRelayOddsSource` drops its club table and names clubs as the vendor does.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `sources/team-reconciliation`: a second spelling of a placed club pairs through its fixtures.
- `sources/odds-relay`: the source no longer renames clubs, and a match listed under two spellings is two rows.

## Impact

- `src/sportsbet/sources/_resolver.py`: a fixture pass after the roster pairing.
- `src/sportsbet/sources/_odds/_odds_relay.py`: the table import and `_map_team` go.
- `src/sportsbet/sources/_odds/_odds_relay_teams.py`: removed.
- Tests of the resolver and of the OddsRelay source, and the sources guide.
- Every odds source paired by `resolve_odds` gains the pairing. A pairing that held before still holds.
