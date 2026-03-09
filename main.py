import pandas as pd
import numpy as np
from src.power_analysis import calculate_sample_size
from src.simulation import run_experiment_simulation
from src.visualization import plot_test_results

def main():
    print("🚀 STARTING OLIST A/B TEST FRAMEWORK\n")

    # 1. PLANNING: How many people do we need?
    # Target: Detect 20% lift on a 3% baseline
    required_n = calculate_sample_size(baseline=0.03, target_lift=0.20)
    print(f"STEP 1: Power Analysis complete. Required N: {required_n:,} per group.")

    # 2. EXECUTION: Run the simulation
    # We'll simulate a 25% true lift to see if our framework catches it
    print("STEP 2: Running simulation and statistical tests...")
    results, economics = run_experiment_simulation(n_customers=50000, true_lift=0.25)

    # 3. REPORTING: Display results
    print("\n" + "="*40)
    print("FINAL EXPERIMENT SUMMARY")
    print("="*40)
    print(f"Statistically Significant: {results['significant']}")
    print(f"P-Value:                  {results['p_value']:.5f}")
    print(f"Observed Relative Lift:    {results['relative_lift']:.2%}")
    print("-" * 40)
    print(f"Total Incremental Revenue: ${economics['incremental_revenue']:,.2f}")
    print(f"Campaign Net Profit:       ${economics['net_profit']:,.2f}")
    print(f"Return on Investment:      {economics['roi']:.2%}")
    print("="*40)

    # 4. VISUALIZATION: Save the chart
    plot_test_results(results)
    print("\n✅ Framework execution finished. Check 'outputs/' for your report chart.")

if __name__ == "__main__":
    main()