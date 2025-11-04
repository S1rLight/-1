import csv

with open(r'train.csv', encoding='utf-8') as file:
    data = csv.DictReader(file)
    filter_data = [row for row in data if row['Pclass']]

result = {}

for info in filter_data:
    person_class = info['Pclass']
    surv = info['Survived']
    result.setdefault(person_class, [0, 0])

    if surv:
        result[person_class][int(surv)] += 1

sorted_result = dict(sorted(result.items(), key=lambda x: x[0]))

for people in sorted_result.values():
    try:
        print(f'{(people[1] / sum(people)):.2f}', end=' ')
    except ZeroDivisionError:
        print(f'{0:.2f}', end=' ')



