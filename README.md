# Soccer-Vision-xG-Predictor
Predicts expected goals (xG), the chance that a shot results in a goal, and serves predictions through an API

## Live demo

Try it in your browser: https://jeg7vjm62ww2dbgzg6xohabjdy0hrolr.lambda-url.us-east-2.on.aws/docs

The first request can take up to 30 seconds while the server wakes up.

## Results

Trained on non-penalty shots from Bayer Leverkusens 2023/2024 season, World Cup 2022, and Euro 2024; a total of 149 matches. 30 matches with 758 shots were kept as hidden matches for testing. Lower log loss is better.

| Model | Log loss |
|---|---|
| Same guess for every shot | 0.317 |
| **This model** | **0.267** |
| StatsBomb xG | 0.242 |


## How it works

a logistic regression model uses five features: the calculated distance to goal, the calculated angle between the posts, whether it was a header (pulled from body type data in statsbomb), how many defenders and keepers (two separate features for each) were in the way (within the calculated angle) of the goal.

## Deployment

Every merge to `main` runs the tests and builds the Docker image. If both pass, GitHub Actions pushes the image to Amazon ECR and updates the AWS Lambda function. GitHub signs in to AWS with short-lived OIDC credentials, so no AWS keys are stored.

## Running the API

``` 
docker build -t soccer-xg .
docker run --rm -p 8000:8000 soccer-xg
```

Open http://127.0.0.1:8000/docs and send a shot to `POST /predict`:

```json
{"x": 108, "y": 40, "header": false, "blockers": 0, "keeper": true}
```

Response: `{"xg": 0.196}`

The pitch is 120 by 80, and the middle of the goal is at x = 120, y = 40.

## Train and test

```
pip install -r requirements.txt
python collect_shots.py
python train_model.py
python -m pytest
```


## Built with

Python, scikit-learn, FastAPI, Docker, pytest and GitHub Actions.

Data from [StatsBomb Open Data](https://github.com/statsbomb/open-data).