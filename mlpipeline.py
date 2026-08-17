import pandas as pd 
from sklearn.model_selection import train_test_split
import os 

from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

print("Python is looking from:", os.getcwd())


data= pd.read_csv("./Data/company_salary.csv")

class DataAnalysis:

    def __init__(self):
        self.data=pd.DataFrame

    def data_description(data:pd.DataFrame):
        print(data.head())
        print(data.describe())
        print(data.info())


DataAnalysis.data_description(data)

x = data.drop("LeftCompany",axis=1)
y = data["LeftCompany"]


numeric_features =[
         "Age",
         "Experience",
         "Salary"
]

categorical_features = [
    "Gender",
    "Department",
    "Education"
]

numeric_pipeline = Pipeline([
    ("imputer",SimpleImputer(strategy="median")),
    ("scaler",StandardScaler())

])


categorical_pipeline = Pipeline(
    [
        ("imputer",SimpleImputer(strategy="most_frequent")),
        ("encoder",OneHotEncoder(handle_unknown="ignore"))

    ]

)


preprocessor = ColumnTransformer(
    [
        ("numeric",numeric_pipeline,numeric_features),
        ("categorical",categorical_pipeline,categorical_features)

    ]
)

model_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('model',LogisticRegression())
 ])


X_train,X_test,y_train,y_test=train_test_split(
    x,
    y,
    test_size=0.2,
    random_state=42
)

model_pipeline.fit(X_train,y_train)

new_employee = pd.DataFrame([{
    "Age": 18,
    "Gender": "Male",
    "Department": "IT",
    "Experience": 4,
    "Education": "B.Tech",
    "Salary": 9000
}])

prediction = model_pipeline.predict(new_employee)
probability = model_pipeline.predict_proba(new_employee)
print(prediction[0])

for class_name, prob in zip(model_pipeline.classes_, probability[0]):
    print(f"{class_name}: {prob * 100:.2f}%")


