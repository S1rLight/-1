import pandas as pd

df = pd.read_csv(
    'train.csv',
    encoding='utf-8',
    on_bad_lines='skip',
    engine='python'
)

groups = df.groupby('Embarked').agg(
    surv_rate=('Survived', 'mean'),
    passengers=('Survived', 'count'),
    survived=('Survived', 'sum')
).round(2)

print(groups)
