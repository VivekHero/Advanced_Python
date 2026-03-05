weather = [
    {'Mumbai': [35, 30, 32]},
    {'Delhi': [27, 31, 34]},
    {'Pune': [32, 26, 30]},
]

# ✅ City with Maximum Temperature
max_city = max(
    weather,
    key=lambda city: max(list(city.values())[0])
)
print("City with Maximum Temp:", list(max_city.keys())[0])

# ✅ City with Minimum Temperature
min_city = min(
    weather,
    key=lambda city: min(list(city.values())[0])
)
print("City with Minimum Temp:", list(min_city.keys())[0])


# ✅ Cities with minimum temperature > 30
for city in weather:
    name = list(city.keys())[0]
    temps = list(city.values())[0]

    if min(temps) > 30:
        print("City with Min Temp > 30:", name)


# ✅ Dictionary → 'City' : 'Average Temp'
avg_temp_dict = {}

for city in weather:
    name = list(city.keys())[0]
    temps = list(city.values())[0]

    avg = sum(temps) / len(temps)
    avg_temp_dict[name] = avg

print("Average Temperature Dictionary:", avg_temp_dict)