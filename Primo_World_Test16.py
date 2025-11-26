import pandas as pd

#Configurations
filepath = 'large_order_data_2024.csv'
output_dir = '' # For your desire

df = pd.read_csv(filepath)
print(df.head(10).to_string())

# Convert transaction_datetime to datetime
df['transaction_datetime'] = pd.to_datetime(df['transaction_datetime'])
df['year_month'] = df['transaction_datetime'].dt.to_period('M')
    
print("=" * 100)
print("TOP 10 SPENDERS BY MONTH")
print("=" * 100)
    
#? Get unique months sorted
months = sorted(df['year_month'].unique())
    
for month in months:
    month_data = df[df['year_month'] == month]
        
    #? Group by customer_no and sum amount
    top_spenders = month_data.groupby('customer_no')['amount'].agg(['sum', 'count']).reset_index()
    top_spenders.columns = ['Customer ID', 'Total Spent', 'Orders']
    top_spenders = top_spenders.sort_values('Total Spent', ascending=False).head(10).reset_index(drop=True)
    top_spenders.index = top_spenders.index + 1  # Start from 1
    top_spenders['Total Spent'] = top_spenders['Total Spent'].round(2)
        
    print(f"\n {month} (Total Sales: ${month_data['amount'].sum():,.2f})")
    print("-" * 100)
    print(top_spenders.to_string())
    

    #? Save result by CSV
    print("\n" + "=" * 100)
    filename = f"top_spenders_{str(month)}.csv"
    # filename = f"{output_dir}/top_spenders_{str(month)}.csv"
    top_spenders.to_csv(filename, index=True, encoding='utf-8-sig')

    print(f"Saved: {filename}")
