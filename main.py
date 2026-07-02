# main.py

import pandas as pd
data=pd.read_csv("crop_yields.csv")
data.head()
data.columns
print(data)
print(data.info)

#data cleaning
"""deleting redundant columns
renaming the columns
dropping duplicates
cleaning individual columns
removing Nan values from columns
Check for some more transformations
"""
print(data.shape)

#checking missing values
print(data.isnull().sum())
#filling empty values
data.fillna(0, inplace=True)
print(data)
#removing missing rows
data.dropna(inplace=True)

#verifying that missing values are removed or not
print(data.isnull().sum())
#checkinng duplicated values
print(data.duplicated().sum())
data.drop_duplicates(inplace=True)
#verifying duplicates removed or not
print(data.duplicated().sum())

#now we are checking data types
print(data.dtypes)
data["year"] = data["year"].astype(int)

print(data.describe())

#now saving cleaned data
data.to_csv("cleaned_crop_yields.csv", index=False)

#Now we are plotting graphs

import pandas as pd
import matplotlib.pyplot as plt

data=pd.read_csv("cleaned_crop_yields.csv")
data=pd.read_csv("crop_yields.csv")

#describing data set

print(data.describe())
#calculating averages of all crops produced
print(data["wheat_production_mt"].mean())
print(data["maize_production_mt"].mean())
print(data["rice_paddy_production_mt"].mean())
print(data["wheat_production_mt"].max())

#Calculating Maximum of production
print(data["wheat_production_mt"].max())
#Calculating Minimum of production
print(data["wheat_production_mt"].min())

#Identify Trends Over Years
print(data[["year", "wheat_production_mt"]])
#comparing crops production over the years
print(data[[
    "maize_production_mt",
    "rice_paddy_production_mt",
    "wheat_production_mt"
]].mean())

#crops production comparison graph
plt.plot(data["year"], data["wheat_production_mt"], label="Wheat")

plt.plot(data["year"], data["rice_paddy_production_mt"], label="Rice")

plt.plot(data["year"], data["maize_production_mt"], label="Maize")

plt.title("Crop Production Comparison")

plt.xlabel("Year")
plt.ylabel("Production")

plt.legend()

plt.show()
#maize production trend
plt.plot(data["year"], data["maize_production_mt"])

plt.title("Maize Production Over Years")
plt.xlabel("Year")
plt.ylabel("Maize Production")

plt.show()
#wheat production trend
import matplotlib.pyplot as plt

plt.plot(data["year"], data["wheat_production_mt"])

plt.title("Wheat Production Over Years")
plt.xlabel("Year")
plt.ylabel("Wheat Production")

plt.show()
#rice production trend
plt.plot(data["year"], data["rice_paddy_production_mt"])

plt.title("Rice Production Over Years")
plt.xlabel("Year")
plt.ylabel("Rice Production")

plt.show()
#detecting outliers and creating our boxplot
plt.boxplot(data["wheat_production_mt"])
plt.title("Wheat Production Outliers")
plt.show()

#regression model training
#importing librariies
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

#load data set
data = pd.read_csv("cleaned_crop_yields.csv")
#Selectiong features and targets(Inputs and outputs)

X = data[["year"]]

y = data["wheat_production_mt"]

#Splitting of Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
#Model Creation
model = LinearRegression()
#trainig of model
model.fit(X_train, y_train)

#making of predictions
predictions = model.predict(X_test)

print(predictions)
#Making of future predictions
future = model.predict([[2030]])

print(future)

#Graph plotting
plt.scatter(X, y)

plt.plot(X, model.predict(X))

plt.title("Wheat Production Regression")

plt.xlabel("Year")

plt.ylabel("Wheat Production")

plt.show()