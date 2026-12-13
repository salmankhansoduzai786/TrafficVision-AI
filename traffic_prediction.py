import pandas as pd
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

model = joblib.load(
    BASE_DIR / "models/traffic_model.pkl"
)

def predict_traffic(hour, day, month,
                    temperature, rain, snow, clouds):

    weekend = int(day >= 5)

    data = pd.DataFrame([{
        "hour": hour,
        "day": day,
        "month": month,
        "weekend": weekend,
        "temp": temperature + 273.15,
        "rain_1h": rain,
        "snow_1h": snow,
        "clouds_all": clouds
    }])

    prediction = max(0, int(model.predict(data)[0]))

    if prediction < 2000:
        status = "Low Traffic"
    elif prediction < 4000:
        status = "Moderate Traffic"
    else:
        status = "Heavy Traffic"

    return prediction, status


if __name__ == "__main__":
    volume, status = predict_traffic(
        17, 0, 11, 25, 0, 0, 30
    )

    print("TrafficVision AI")
    print("Predicted vehicles per hour:", volume)
    print("Traffic condition:", status)