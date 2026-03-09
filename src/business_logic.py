import pandas as pd
import numpy as np
def calculate_campaign_economics(n_treatment, lift_rate, avg_order_value, discount_val=0.15):
    """
    Calculates the financial impact of the A/B test.
    
    Parameters:
    -----------
    n_treatment : int
        Number of people who received the discount
    lift_rate : float
        The absolute difference in conversion (e.g., 0.006 for 0.6% lift)
    avg_order_value : float
        Average spend per customer (Olist avg is ~$120)
    discount_val : float
        The discount percentage (15% = 0.15)
    """
    
    # 1. How many EXTRA customers bought because of the email?
    incremental_customers = n_treatment * lift_rate
    
    # 2. Revenue from those new customers
    incremental_revenue = incremental_customers * avg_order_value
    
    # 3. Cost of the discount (The "Cannibalization")
    # We gave a discount to EVERYONE in the treatment group who bought.
    # Estimated buyers in treatment = n_treatment * (baseline + lift)
    total_treatment_buyers = n_treatment * (0.03 + lift_rate)
    cost_of_discounts = total_treatment_buyers * (avg_order_value * discount_val)
    
    # 4. Net Profit
    net_profit = incremental_revenue - cost_of_discounts
    roi = (net_profit / cost_of_discounts) if cost_of_discounts > 0 else 0
    
    return {
        'incremental_revenue': incremental_revenue,
        'cost_of_discounts': cost_of_discounts,
        'net_profit': net_profit,
        'roi': roi
    }

if __name__ == "__main__":
    # Test with our experiment numbers
    stats = calculate_campaign_economics(
        n_treatment=13887,
        lift_rate=0.006,       # 3.6% - 3.0%
        avg_order_value=120    # Average Olist basket
    )
    
    print("--- BUSINESS IMPACT ANALYSIS ---")
    print(f"Incremental Revenue:  ${stats['incremental_revenue']:,.2f}")
    print(f"Cost of Discounts:    ${stats['cost_of_discounts']:,.2f}")
    print(f"Net Profit/Loss:      ${stats['net_profit']:,.2f}")
    print(f"ROI:                  {stats['roi']:.2%}")

def load_and_prep_olist_data(orders_path):
    """
    Loads real Olist data and identifies the pool of customers for the test.
    """
    df = pd.read_csv(orders_path)
    
    # Identify customers by their unique ID
    # In Olist, 'customer_unique_id' is what tracks a person across orders
    # For this exercise, we'll simulate the 'segment' based on their order count
    customer_counts = df.groupby('customer_id').size().reset_index(name='order_count')
    
    # Create segments: High (3+ orders), Medium (2 orders), Low (1 order)
    conditions = [
        (customer_counts['order_count'] >= 3),
        (customer_counts['order_count'] == 2),
        (customer_counts['order_count'] == 1)
    ]
    choices = ['High-Value', 'Medium-Value', 'Low-Value']
    customer_counts['segment'] = np.select(conditions, choices, default='Low-Value')
    
    return customer_counts