# main.py
from models import FuelDispenser, CarWash

# Create assets
pump1 = FuelDispenser("Pump 1", liters_sold=500, price_per_liter=450)
pump2 = FuelDispenser("Pump 2", liters_sold=300, price_per_liter=460)
wash1 = CarWash("Wash 1", cars_serviced=20, price_per_wash=2000)
wash2 = CarWash("Wash 2", cars_serviced=15, price_per_wash=2200)

# Store all assets in a list
assets = [pump1, pump2, wash1, wash2]

# Calculate total revenue
total_revenue = 0
for asset in assets:
    revenue = asset.calculate_revenue()
    print(f"{asset.name} generated revenue: ₦{revenue}")
    total_revenue += revenue

print(f"\nTotal station revenue: ₦{total_revenue}")