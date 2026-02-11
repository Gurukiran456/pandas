import pandas as pd
products=pd.Series([700,150,300], index=["Laptop", "Mouse", "Keyboard"])
products.loc["Laptop"]
print("product:\n",products)
print("\n")
laptop_price = products['Laptop']
print(" laptop price:\n", laptop_price)
print("\n")
first_2 = products.iloc[0:2]
print("series_slicing:\n",first_2)