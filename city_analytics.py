"""Illustrative Pakistan city traffic scenarios; NOT observed Pakistani traffic data."""
from traffic_prediction import predict_traffic
CITIES = ["Lahore", "Karachi", "Islamabad", "Rawalpindi", "Faisalabad", "Multan", "Peshawar", "Quetta", "Sialkot", "Gujranwala", "Hyderabad", "Bahawalpur"]
# Demonstration multipliers are deliberately illustrative, not measured or calibrated.
FACTORS = {"Lahore":1.12,"Karachi":1.28,"Islamabad":0.83,"Rawalpindi":0.95,"Faisalabad":0.92,"Multan":0.78,"Peshawar":0.84,"Quetta":0.67,"Sialkot":0.74,"Gujranwala":0.86,"Hyderabad":0.75,"Bahawalpur":0.62}
def city_profile(city):
    if city not in FACTORS: raise ValueError("Unknown city")
    return {"name":city,"scenario_factor":FACTORS[city],"data_source":"Illustrative scenario based on US-trained baseline"}
def city_hourly_forecast(city, day=0, month=11, temp=25):
    factor=city_profile(city)["scenario_factor"]
    return [round(predict_traffic(h,day,month,temp,0,0,30)[0]*factor) for h in range(24)]
def city_comparison():
    base=predict_traffic(17,0,11,25,0,0,30)[0]
    rows=[]
    for city in CITIES:
        volume=round(base*FACTORS[city])
        rows.append({"City":city,"Illustrative volume":volume,"Congestion":"Heavy" if volume>=4000 else "Moderate" if volume>=2000 else "Low"})
    return rows
