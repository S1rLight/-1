import pandas as pd

df = pd.read_csv(
    'train.csv',
    encoding='utf-8',
    on_bad_lines='skip',
    engine='python'
)

survivors = df[df['Survived'] == 1].dropna(subset=['Age'])

average_age = round(survivors['Age'].mean(), 2)
print(average_age)