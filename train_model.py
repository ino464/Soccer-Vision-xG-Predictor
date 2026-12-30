import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import log_loss

shots = pd.read_csv("shots.csv")

# Angle between the two goalposts, seen from where the shot was taken
to_far_post = np.arctan2(44 - shots["y"], 120 - shots["x"])
to_near_post = np.arctan2(36 - shots["y"], 120 - shots["x"])
shots["angle"] = np.degrees(to_far_post - to_near_post)
shots["header"] = (shots["shot_body_part"] == "Head").astype(int)
print("Headers:", shots["header"].sum())

# Compare misses (0) with goals (1)
print(shots.groupby("goal")[["distance", "angle"]].mean())

# Keep 20% of the matches hidden for testing
splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train_rows, test_rows = next(splitter.split(shots, groups=shots["match_id"]))
train, test = shots.iloc[train_rows], shots.iloc[test_rows]

# Learn from the training shots
features = ["distance", "angle", "header", "blockers", "keeper"]
model = LogisticRegression()
model.fit(train[features], train["goal"])

# Predict the chance of a goal for three shots
examples = pd.DataFrame({"distance": [12, 12, 27.2], "angle": [36.9, 36.9, 14.8], "header": [0, 0, 0], "blockers": [0, 0, 0], "keeper": [1, 0, 0]})
examples["goal_chance"] = model.predict_proba(examples[features])[:, 1]
print(examples)

# Test on the hidden matches
test = test.copy()
test["my_xg"] = model.predict_proba(test[features])[:, 1]

print("Shots tested:", len(test))
print("Real goals:", test["goal"].sum())
print("My expected goals:", test["my_xg"].sum().round(1))
print("StatsBomb expected goals:", test["shot_statsbomb_xg"].sum().round(1))

# Lower is better
baseline = [train["goal"].mean()] * len(test)
print("Same guess every time:", round(log_loss(test["goal"], baseline), 3))
print("My model:", round(log_loss(test["goal"], test["my_xg"]), 3))
print("StatsBomb:", round(log_loss(test["goal"], test["shot_statsbomb_xg"]), 3))

# Split shots into five groups, from worst chances to best
test["group"] = pd.qcut(test["my_xg"], 5, labels=False) + 1
print(test.groupby("group")[["my_xg", "goal"]].mean().round(3))


# Save the trained model so other programs can use it
joblib.dump(model, "model.joblib")
print("Saved model.joblib")