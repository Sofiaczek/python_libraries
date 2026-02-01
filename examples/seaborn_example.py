"""
Przykład użycia biblioteki Seaborn
Wizualizacja danych statystycznych
"""

import seaborn as sns
import matplotlib.pyplot as plt

# wbudowany zestaw danych
data = sns.load_dataset("tips")

sns.scatterplot(data=data, x="total_bill", y="tip")
plt.title("Zależność napiwku od rachunku")

plt.show()
