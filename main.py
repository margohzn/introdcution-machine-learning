import pandas as pd 
import numpy as np 

data = pd.read_csv("Data.csv")

print(data.head())
print(data.info())

#replcing all the empty values with NAN 
data.replace("", np.nan, inplace = True)

print(data)