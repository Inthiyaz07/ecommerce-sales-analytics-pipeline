import pandas as pd

data = {
    "CustomerID": [101, 102, 103],
    "Recency": [5, 15, 30],
    "Frequency": [10, 5, 2],
    "Monetary": [50000, 12000, 5000]
}

rfm = pd.DataFrame(data)

print(rfm)