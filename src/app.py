import pandas as pd

df = pd.DataFrame(
    {
         "Name" : ["Ryan", "Mateus", "Artur"],
         "Age" : [23, 26, 24],
         "Weight" : ["90kg", "80kg", "67kg"]
    }
)

ages = pd.Series([21, 32, 45, 59, 12, 19, 79], name = "Ages")


print(ages.describe())