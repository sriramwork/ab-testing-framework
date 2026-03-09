from src.power_analysis import calculate_sample_size, plot_sample_size_sensitivity
import matplotlib.pyplot as plt

# 1. Calculate the 'Magic Number' for Olist
# We want to see if we can boost the 3% return rate by 20%
n_required = calculate_sample_size(
    baseline=0.03, 
    target_lift=0.20, 
    power=0.80, 
    alpha=0.05
)

print(f"\n✅ SUCCESS: To detect a 20% lift, Olist needs {n_required:,} customers per group.")

# 2. Generate a visual sensitivity plot
# This shows stakeholders how much data we need for different lift targets
fig = plot_sample_size_sensitivity(baseline=0.03)
plt.show()