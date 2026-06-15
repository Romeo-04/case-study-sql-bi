import pandas as pd
import numpy as np

customers = pd.read_csv("archive/olist_customers_dataset.csv")

duplicates = customers[customers["customer_unique_id"]=="4c93744516667ad3b8f1fb645a3116a4"]

print(duplicates)