"""
Przykład użycia biblioteki Matplotlib
Tworzenie prostego wykresu liniowego
"""

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y)
plt.title("Przykładowy wykres liniowy")
plt.xlabel("Oś X")
plt.ylabel("Oś Y")

plt.show()
