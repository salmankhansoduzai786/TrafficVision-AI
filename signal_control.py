def calculate_signal_time(vehicles):
    if vehicles < 1000:
        return 15
    elif vehicles < 2000:
        return 30
    elif vehicles < 4000:
        return 45
    else:
        return 60


def smart_signal(traffic, emergency=None):

    if emergency in traffic:
        priority = emergency
    else:
        priority = max(traffic, key=traffic.get)

    signals = {}

    for road, vehicles in traffic.items():

        if road == priority:
            signals[road] = {
                "signal": "GREEN",
                "duration": calculate_signal_time(vehicles)
            }
        else:
            signals[road] = {
                "signal": "RED",
                "duration": 0
            }

    return signals


if __name__ == "__main__":

    traffic = {
        "North": 1200,
        "South": 4500,
        "East": 2300,
        "West": 800
    }

    print("SMART TRAFFIC CONTROL")
    print("-" * 30)

    result = smart_signal(traffic)

    for road, info in result.items():
        print(road, ":", info)

    print("\nEMERGENCY MODE")

    result = smart_signal(traffic, emergency="East")

    for road, info in result.items():
        print(road, ":", info)