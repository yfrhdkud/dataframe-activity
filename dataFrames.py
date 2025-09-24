import pandas as pd
import numpy as np

exam_data = {

            "name":["Anastasia", "Dima","Katherine", "James", "Emily", "Michael","Matthew","Laura", "Kevin","Jones"],
            "Score": [12.5,15.5, 90.9, np.nan, 9, 20, 14.5, np.nan, 9, 19],
            "attempts" : [1,2,3,4,5,6,7,8,9,0],
            "qualify": ["yes", "no", "yes", "yes", "yes", "yes", "no", "no", "yes", "no"]

}

df2 = pd.read_csv("imdb_top_1000.csv")
print(df2.head(11))
print(df2.tail())

labels = ['a','b','c','d','e','f','g','h','i','j']
mVAR = pd.Series(exam_data)

df = pd.DataFrame(exam_data, index = labels)
print(f"Summary of exams: {df.info()}")
print(df.to_string())
print(df.loc['a'],df.loc['j'])
print(mVAR)

