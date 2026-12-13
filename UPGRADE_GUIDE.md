# TrafficVision AI 4.0 — upgrade and viva guide

## Setup on Mac (VS Code terminal inside this folder)

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py
```

Open http://localhost:8501. The first install (especially torch/ultralytics) can take time. Use Python 3.10–3.12 for best compatibility. Keep the Streamlit terminal running.

## Machine-learning viva: first seven compulsory stages

1. **Data gathering**: The included `dataset/Metro_Interstate_Traffic_Volume.csv.gz` is an existing US interstate traffic dataset, not Pakistan city measurements.
2. **Data loading**: `train_model.py` loads the CSV using `pd.read_csv`.
3. **EDA**: `data_analysis.py` explores dataset distributions; check dataset columns and descriptive statistics.
4. **Preprocessing**: `train_model.py` parses date/time, sorts, removes duplicates and missing observations, derives hour/day/month/weekend.
5. **Train/test split**: Chronological 80/20 split in `train_model.py`.
6. **Training**: RandomForestRegressor fits time and weather predictors in `train_model.py`.
7. **Evaluation**: R², MAE, RMSE computed on the held-out set. Original saved metrics may not include RMSE until retraining.

`python3 train_model.py` regenerates the model and metrics, but may take a while. The shipped model/metrics are preserved and not retrained during this upgrade.

## Pakistan city scenarios

The 12-city selector and comparisons in `city_analytics.py` use explicitly **illustrative multipliers** applied to predictions from a model trained on a **US** dataset. They are not measured, validated or real-time Pakistani city forecasts. For scientifically meaningful city forecasts, collect licensed Pakistani road sensor observations and retrain/evaluate on each city.

## Animated signals

`traffic_simulation.py` renders a canvas demo of car/bus/truck/motorcycle shapes with traffic-light logic. It is a schematic simulation, not real video or physical intersection control.

## Updating existing GitHub repository

Back up your old project, copy these files into the **same cloned repository**, then from the repository folder:

```bash
git status
git add .
git commit -m "Upgrade TrafficVision AI to v4 city analytics and ML workflow"
git push origin main
```

If your branch is not `main`, replace it with your current branch. If you downloaded a ZIP instead of cloning, the folder may not have a `.git` directory; clone the existing repository first and copy the upgraded files into it.
