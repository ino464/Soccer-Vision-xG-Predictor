import numpy as np
import pandas as pd

shots = pd.read_csv("shots.csv")

# Angle between the two goalposts, seen from where the shot was taken
to_far_post = np.arctan2(44 - shots["y"], 120 - shots["x"])
to_near_post = np.arctan2(36 - shots["y"], 120 - shots["x"])
shots["angle"] = np.degrees(to_far_post - to_near_post)

# Compare misses (0) with goals (1)
print(shots.groupby("goal")[["distance", "angle"]].mean())