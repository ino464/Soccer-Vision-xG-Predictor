import pandas as pd
from statsbombpy import sb

# Leverkusen 2023/24, World Cup 2022, Euro 2024
competitions = [(9, 281), (43, 106), (55, 282)]
columns = ["match_id", "player", "team", "location", "shot_type", "shot_outcome", "shot_statsbomb_xg", "shot_body_part", "shot_freeze_frame"]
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

def is_in_triangle(shot, person):
    x, y = shot["location"][:2]
    person_x, person_y = person["location"]
    if person_x <= x:
        return False  # behind the shooter
    # How far along the way to the goal line they are, 0 to 1
    progress = (person_x - x) / (120 - x)
    left_edge = y + (36 - y) * progress
    right_edge = y + (44 - y) * progress
    return left_edge <= person_y <= right_edge

def count_blockers(shot):
    blockers = 0
    for person in shot["shot_freeze_frame"]:
        is_keeper = person["position"]["name"] == "Goalkeeper"
        if person["teammate"] or is_keeper:
            continue  # skip this person
        if is_in_triangle(shot, person):
            blockers += 1
    return blockers

def keeper_in_way(shot):
    for person in shot["shot_freeze_frame"]:
        is_keeper = person["position"]["name"] == "Goalkeeper"
        if is_keeper and not person["teammate"] and is_in_triangle(shot, person):
            return 1
    return 0

shots["blockers"] = shots.apply(count_blockers, axis=1)
shots["keeper"] = shots.apply(keeper_in_way, axis=1)
print(shots.groupby("blockers")["goal"].agg(["count", "mean"]))
print(shots.groupby("keeper")["goal"].agg(["count", "mean"]))

shots["distance"] = ((shots["x"] - 120) ** 2 + (shots["y"] - 40) ** 2) ** 0.5


shots.drop(columns=["location", "shot_freeze_frame"]).to_csv("shots.csv", index=False)
print(len(shots), "shots,", shots["goal"].sum(), "goals")