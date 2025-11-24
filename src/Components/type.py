import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Number of rows
n = 3857  # exactly 3,857 rows

# Helper function for random dates
def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

# Possible values for categorical columns
methods = ['S', 'SP', 'PI', 'PN', 'SN', 'NB', 'VB', 'W', 'SA', 'SS']
types = ['br', 'h', 'u', 't', 'dev site', 'o res']
sellers = ['Harcourts', 'Jellis', 'Buxton', 'Hocking', 'Ray White']
regions = ['North', 'North West', 'North East', 'West', 'South', 'South East', 'East']
councils = ['Yarra','Stonnington','Port Phillip','Banyule','Manningham','Monash','Hume','Maribyrnong','Darebin','Kingston']
suburbs = ['Abbotsford','Aberfeldie','Airport West','Albanvale','Alphington']

# Generate the dataset
data = {
    'Rooms': np.random.randint(1, 6, size=n),
    'Price': np.random.randint(500000, 3000000, size=n),
    'Method': np.random.choice(methods, size=n),
    'Type': np.random.choice(types, size=n),
    'SellerG': np.random.choice(sellers, size=n),
    'Date': [random_date(datetime(2019,1,1), datetime(2020,12,31)).strftime('%Y-%m-%d') for _ in range(n)],
    'Distance': np.round(np.random.uniform(0.5, 50.0, size=n), 1),
    'Regionname': np.random.choice(regions, size=n),
    'Propertycount': np.random.randint(50, 300, size=n),
    'Bedroom2': np.random.randint(1, 6, size=n),
    'Bathroom': np.random.randint(1, 4, size=n),
    'Car': np.random.randint(0, 4, size=n),
    'Landsize': np.random.randint(50, 2000, size=n),
    'BuildingArea': np.random.randint(50, 500, size=n),
    'CouncilArea': np.random.choice(councils, size=n),
    'YearBuilt': np.random.randint(1900, 2021, size=n),
    'CouncilRate': np.round(np.random.uniform(1000, 5000, size=n), 2),
    'Lattitude': np.round(np.random.uniform(-38.5, -37.5, size=n), 6),
    'Longtitude': np.round(np.random.uniform(144.5, 145.5, size=n), 6),
    'RegionCode': np.random.randint(1, 10, size=n),
    'Suburb': np.random.choice(suburbs, size=n)
}

df = pd.DataFrame(data)

# Save CSV
df.to_csv('Melbourne_housing_SAMPLE.csv', index=False)

print("CSV file created with shape:", df.shape)
