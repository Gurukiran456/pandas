import pandas as pd
named=pd.Series([85,None,92,45,None,78,55])
o_s=named.isnull()
f_s=named.fillna(0)
f_r=f_s[f_s > 60]
print("original_series:\n ", o_s)
print("\n")
print("filled_series:\n ", f_s)
print("\n")
print("filtered_result:\n ", f_r)