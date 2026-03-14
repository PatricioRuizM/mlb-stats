import statsapi
stats = ["homeRuns", "battingAverage", "rbi", "era", "strikeouts"]
for stat in stats:
    print(f"\n--- {stat} ---")
    print(statsapi.league_leaders(stat, season= 2025))