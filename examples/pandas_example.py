"""
Przykład użycia biblioteki Pandas
Podstawowa analiza danych tabelarycznych
"""

import pandas as pd

data = {
    "Imię": ["Anna", "Jan", "Piotr"],
    "Wiek": [22, 25, 30]
}

df = pd.DataFrame(data)
print(df)
