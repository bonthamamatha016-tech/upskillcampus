# Smart City Traffic Forecasting

print("Smart City Traffic Forecasting Project")

traffic_data = [120, 150, 180, 210, 170]

average = sum(traffic_data) / len(traffic_data)

print("Average Traffic:", average)

if average > 170:
    print("Traffic Prediction: Heavy Traffic")
else:
    print("Traffic Prediction: Moderate Traffic")

print("Forecast completed successfully.")