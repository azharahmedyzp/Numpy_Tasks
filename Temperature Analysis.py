import numpy as np

# Task 1: Temperature Analysis
print("=== TASK 1: TEMPERATURE ANALYSIS ===")
temps = np.array([
    [30, 32, 31, 29, 28, 27, 26],  # City A
    [22, 21, 23, 24, 25, 26, 24],  # City B
    [15, 17, 16, 18, 19, 20, 21]   # City C
])

# 1. Maximum temperature in City A
city_a_max = np.max(temps[0])
print(f"1. City A maximum temperature: {city_a_max}°C")

# 2. Day with highest temperature across all cities
overall_max = np.max(temps)
max_day = np.unravel_index(np.argmax(temps), temps.shape)
day_index = max_day[1] + 1  # Days start from 1
print(f"2. Highest temperature: {overall_max}°C on Day {day_index} (City A)")

# 3. Compare City A and City B
city_a_avg = np.mean(temps[0])
city_b_avg = np.mean(temps[1])
warmer_city = "City A" if city_a_avg > city_b_avg else "City B"
print(f"3. City A avg: {city_a_avg:.1f}°C, City B avg: {city_b_avg:.1f}°C")
print(f"   {warmer_city} is generally warmer!")

print("\n" + "="*50 + "\n")