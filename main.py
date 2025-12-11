import pandas as pd
pd.plotting.register_matplotlib_converters()
#%matplotlib inline (Doesn't work for vs code)
import matplotlib.pyplot as plt
import seaborn as sns

print("Setup Complete")

data_filepath = "/Users/oopcruz/Documents/Data-Science/Data.csv"

data_cont = pd.read_csv(data_filepath, index_col="Height (Inches)")

print(data_cont.head())
    
