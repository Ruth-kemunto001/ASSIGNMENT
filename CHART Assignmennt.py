import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tabulate import tabulate


df = pd.read_csv("FAOSTAT_data_7-23-2022.csv", usecols=['Year', 'Area', 'Value', 'Item'])

ghana_df = df[df['Area'] == 'Ghana']
ivory_df = df[df['Area'] == "Côte d'Ivoire"]

print("\n=== GHANA DATA ===")
print(tabulate(ghana_df, headers="keys", tablefmt='grid'))

print("\n=== IVORY COAST DATA ===")
print(tabulate(ivory_df, headers="keys", tablefmt='grid'))


ghana_yield = ghana_df[ghana_df['Item'] == 'Yield']
ivory_yield = ivory_df[ivory_df['Item'] == 'Yield']

ghana_area = ghana_df[ghana_df['Item'] == 'Area harvested']
ivory_area = ivory_df[ivory_df['Item'] == 'Area harvested']


plt.figure(figsize=(12, 6))
plt.subplot(2, 2, 1)
plt.scatter(ghana_yield['Year'], ghana_yield['Value'], color='green')
plt.title("Ghana Yield by Year")
plt.xlabel("Year")
plt.ylabel("Yield")

plt.subplot(2, 2, 2)
plt.scatter(ivory_yield['Year'], ivory_yield['Value'], color='orange')
plt.title("Ivory Coast Yield by Year")
plt.xlabel("Year")
plt.ylabel("Yield")


plt.subplot(2, 2, 3)
plt.bar(ghana_area['Year'], ghana_area['Value'], color='blue')
plt.title("Ghana Area Harvested by Year")
plt.xlabel("Year")
plt.ylabel("Area Harvested")

plt.subplot(2, 2, 4)
plt.bar(ivory_area['Year'], ivory_area['Value'], color='red')
plt.title("Ivory Coast Area Harvested by Year")
plt.xlabel("Year")
plt.ylabel("Area Harvested")

plt.tight_layout()
plt.show()