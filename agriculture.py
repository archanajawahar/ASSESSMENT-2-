

farms = [
    {
        "farm_name": "Green Valley",
        "crop_type": "Wheat",
        "area_acres": 120,
        "yield_tons": 78,
    },
    {
        "farm_name": "Sunrise Farms",
        "crop_type": "Corn",
        "area_acres": 90,
        "yield_tons": 65,
    },
    {
        "farm_name": "Riverbend",
        "crop_type": "Soybean",
        "area_acres": 55,
        "yield_tons": 42,
    },
    {
        "farm_name": "Harvest Hill",
        "crop_type": "Rice",
        "area_acres": 70,
        "yield_tons": 53,
    },
    {
        "farm_name": "Meadowcrest",
        "crop_type": "Barley",
        "area_acres": 40,
        "yield_tons": 36,
    },
]

# Calculate productivity for each farm and store it.
for farm in farms:
    farm["yield_per_acre"] = farm["yield_tons"] / farm["area_acres"]

# Find the farm with the highest productivity.
best_farm = max(farms, key=lambda item: item["yield_per_acre"])

# Calculate average yield per acre across all farms.
average_yield_per_acre = sum(farm["yield_per_acre"] for farm in farms) / len(farms)

# Farms producing more than 50 tons.
farms_over_50_tons = [farm for farm in farms if farm["yield_tons"] > 50]

# Sort farms by productivity (descending)
sorted_by_productivity = sorted(farms, key=lambda item: item["yield_per_acre"], reverse=True)

print("Farm Productivity Analysis")
print("==========================")
print()
print("Yield per acre for each farm:")
for farm in farms:
    print(
        f"- {farm['farm_name']} ({farm['crop_type']}): "
        f"{farm['yield_per_acre']:.2f} tons/acre"
    )

print()
print("Farm with highest productivity:")
print(
    f"- {best_farm['farm_name']} ({best_farm['crop_type']}), "
    f"{best_farm['yield_per_acre']:.2f} tons/acre"
)

print()
print(f"Average yield per acre: {average_yield_per_acre:.2f} tons/acre")

print()
print("Farms producing more than 50 tons:")
if farms_over_50_tons:
    for farm in farms_over_50_tons:
        print(f"- {farm['farm_name']} ({farm['yield_tons']} tons)")
else:
    print("- None")

print()
print("Farms sorted by productivity (highest to lowest):")
for farm in sorted_by_productivity:
    print(
        f"- {farm['farm_name']}: {farm['yield_per_acre']:.2f} tons/acre "
        f"({farm['yield_tons']} tons, {farm['area_acres']} acres)"
    )
