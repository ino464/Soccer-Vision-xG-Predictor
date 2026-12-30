import pandas as pd
from statsbombpy import sb

# Leverkusen 2023/24, World Cup 2022, Euro 2024
competitions = [(9, 281), (43, 106), (55, 282)]
columns = ["match_id", "player", "team", "location", "shot_type", "shot_outcome", "shot_statsbomb_xg", "shot_body_part"]
all_shots = []

# Collect the shots from every match
for competition_id, season_id in competitions:
    matches = sb.matches(competition_id=competition_id, season_id=season_id)
    for match_id in matches["match_id"]:
        events = sb.events(match_id=match_id)
        all_shots.append(events.loc[events["type"] == "Shot", columns])
        print("Loaded match", match_id)

# Join them into one table and leave out penalties
shots = pd.concat(all_shots, ignore_index=True)
shots = shots[shots["shot_type"] != "Penalty"]

# Split the location, and mark goals as 1 and misses as 0
shots["x"] = shots["location"].str[0]
shots["y"] = shots["location"].str[1]
shots["goal"] = (shots["shot_outcome"] == "Goal").astype(int)

shots["distance"] = ((shots["x"] - 120) ** 2 + (shots["y"] - 40) ** 2) ** 0.5


shots.drop(columns="location").to_csv("shots.csv", index=False)
print(len(shots), "shots,", shots["goal"].sum(), "goals")