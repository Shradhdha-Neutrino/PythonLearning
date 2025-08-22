import pandas as pd
from io import StringIO

data = {
    'names' : ['Alice','john','Bob'],
    'age' : [28,32,12]
}

df = pd.DataFrame(data)

print(df)

filtered = df[df['age'] > 30]
print(filtered)


csv_data = """
PassengerId,Survived,Pclass,Name,Sex,Age
1,0,3,Braund, Mr. Owen Harris,male,22
2,1,1,Cumings, Mrs. John Bradley (Florence Briggs Thayer),female,38
3,1,3,Heikkinen, Miss. Laina,female,26
"""

df = pd.read_csv(StringIO(csv_data))
# print(df.head())
# print(df.info())
# print(df.describe())

df = df.drop(['Pclass'], axis=1)
print(df)
