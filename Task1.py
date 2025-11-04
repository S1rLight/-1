import csv

with open('train.csv', encoding='utf-8') as file:
    data = csv.DictReader(file)
    filter_data = [row for row in data if row['Survived'] and row['Age']]

ages_of_survivors = [
    float(row['Age'])
    for row in filter_data
    if int(row['Survived'])
]

average_age = sum(ages_of_survivors) / len(ages_of_survivors)
print(round(average_age, 2))



