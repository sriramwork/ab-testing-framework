import pandas as pd
from src.power_analysis import calculate_sample_size
from src.randomization import create_stratified_split
from src.business_logic import load_and_prep_olist_data

def run_real_analysis():
    print("📂 LOADING REAL OLIST DATA...")
    
    # 1. Load data (Assuming you have the CSV in the data/ folder)
    # If you don't have the file yet, this will show you exactly what's missing
    try:
        customers = load_and_prep_olist_data('data/olist_orders_dataset.csv')
    except FileNotFoundError:
        print("❌ Error: Place 'olist_orders_dataset.csv' in the 'data/' folder first!")
        return

    # 2. Power Analysis
    required_n = calculate_sample_size(baseline=0.03, target_lift=0.20)
    
    # 3. Stratified Split on REAL customers
    print(f"🎯 Splitting {len(customers)} real customers into A/B groups...")
    allocated_df = create_stratified_split(customers, 'segment', required_n)
    
    # 4. Export for Marketing
    allocated_df.to_csv('outputs/marketing_campaign_list.csv', index=False)
    print("✅ SUCCESS: 'outputs/marketing_campaign_list.csv' is ready for the Email Team!")
    print(allocated_df.groupby('ab_group')['segment'].value_counts().unstack())

if __name__ == "__main__":
    run_real_analysis()