import joblib
import numpy as np
import pandas as pd

model = joblib.load("model.joblib")


def predict_xg(x, y, header, blockers, keeper):
    distance = np.hypot(120 - x, 40 - y)
    to_far_post = np.arctan2(44 - y, 120 - x)
    to_near_post = np.arctan2(36 - y, 120 - x)
    angle = np.degrees(to_far_post - to_near_post)

    shot = pd.DataFrame({"distance": [distance], "angle": [angle], "header": [header], "blockers": [blockers], "keeper": [keeper]})
    return model.predict_proba(shot)[0, 1]


if __name__ == "__main__":
    print("With keeper:", round(predict_xg(x=108, y=40, header=0, blockers=0, keeper=1), 3))
    print("Open goal:", round(predict_xg(x=108, y=40, header=0, blockers=0, keeper=0), 3))