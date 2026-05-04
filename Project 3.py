import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('company_sales_data.csv')

plt.plot(df['month_number'], df['total_profit'], linestyle=':', marker='o', color='red', markerfacecolor='black', linewidth=3)
plt.show()

products = ['facecream', 'facewash', 'toothpaste', 'bathingsoap', 'shampoo', 'moisturizer']
for product in products:
    plt.plot(df['month_number'], df[product], marker='o', linewidth=3, label=product)
plt.legend()
plt.show()

plt.bar(df['month_number'] - 0.2, df['facecream'], width=0.4, label='Face Cream', align='center')
plt.bar(df['month_number'] + 0.2, df['facewash'], width=0.4, label='Face Wash', align='center')
plt.xticks(df['month_number'])
plt.legend()
plt.show()
