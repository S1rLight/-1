import pandas as pd

df = pd.read_csv(
    'train.csv',
    encoding='utf-8',
    on_bad_lines='skip',
    engine='python'
)

groups = df.groupby('Pclass')['Survived'].mean().round(2)
print(groups)