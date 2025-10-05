import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sqlalchemy import create_engine


engine = create_engine("postgresql+psycopg2://postgres:pass%40123@localhost:5432/tradesdb")

df = pd.read_sql("SELECT * FROM trade_reconciliation", engine)
print("Data loaded successfully!")
print(df.head())

matched=(df['status']=="Matched").sum()
mismatched=(df['status']=="Mismatched").sum()
print(matched)
print(mismatched)
fig, axs=plt.subplots(2,2, figsize=(14,10))
plt.suptitle("Trade Reconciliation Dashboard " ,fontsize=18,fontweight='bold')
bar_data = pd.DataFrame({
    "status": ["Matched", "Mismatched"],
    "count": [matched, mismatched]
})

sns.barplot(ax=axs[0, 0], data=bar_data, x="status", y="count",
            palette=['#2ecc71', '#e74c3c'], hue="status",legend=False)

axs[0,0].set_title("Matched Vs Mismatched")
axs[0,0].set_xlabel("status")
axs[0,0].set_ylabel("Count")
sns.histplot(df['price'], bins=10, kde=True, color='skyblue', ax=axs[0, 1])
axs[0, 1].set_title("Distribution of Booked Prices")
axs[0, 1].set_xlabel("Price")
axs[0, 1].set_ylabel("Frequency")

# --- Plot 3: Quantity vs Price Executed (Scatter) ---
sns.scatterplot(ax=axs[1, 0], data=df, x='quantity', y='price_executed', hue='status', palette='coolwarm')
axs[1, 0].set_title("Quantity vs Executed Price")
axs[1, 0].set_xlabel("Quantity")
axs[1, 0].set_ylabel("Executed Price")

# --- Plot 4: Booked vs Executed Price per Trade (Line) ---
if 'transaction_id' in df.columns:
    df_sorted = df.sort_values('transaction_id')
    axs[1, 1].plot(df_sorted['transaction_id'], df_sorted['price'], marker='o', label='Booked Price')
    axs[1, 1].plot(df_sorted['transaction_id'], df_sorted['price_executed'], marker='x', label='Executed Price')
    axs[1, 1].set_title("Booked vs Executed Price per Trade")
    axs[1, 1].set_xlabel("Transaction ID")
    axs[1, 1].set_ylabel("Price")
    axs[1, 1].legend()
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()
