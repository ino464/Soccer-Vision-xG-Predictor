import matplotlib.pyplot as plt
from mplsoccer import VerticalPitch
from statsbombpy import sb

matches = sb.matches(competition_id=9, season_id=281)
events = sb.events(match_id=matches.iloc[0]["match_id"])
shots = events[events["type"] == "Shot"]

pitch = VerticalPitch(pitch_type="statsbomb", half=True)
fig, ax = pitch.draw()

for _, shot in shots.iterrows():
    x, y = shot["location"][:2]
    color = "green" if shot["shot_outcome"] == "Goal" else "red"
    pitch.scatter(x, y, s=shot["shot_statsbomb_xg"] * 1000, c=color, alpha=0.6, ax=ax)

plt.show()