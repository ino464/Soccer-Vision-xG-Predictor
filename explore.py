from statsbombpy import sb

matches = sb.matches(competition_id=9 , season_id=281)  #9 is bundesliga, 281 is 23/24 season
print(len(matches), "matches found")

events = sb.events(match_id=matches.iloc[0]["match_id"])
shots = events[events["type"] == "Shot"]
print(shots[["player", "team", "location", "shot_outcome", "shot_statsbomb_xg"]])