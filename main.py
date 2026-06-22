import pandas as pd

print("E-Commerce Sales Analytics Pipeline")

sales_data = {
    "Product": ["Laptop", "Mouse", "Keyboard"],
    "Quantity": [10, 50, 30],
    "UnitPrice": [50000, 500, 1500]
}

df = pd.DataFrame(sales_data)

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print(df)

print("Total Revenue:", df["Revenue"].sum())