import csv
from pprint import pprint
with open(r'train.csv', encoding='utf-8') as file:
    data = csv.DictReader(file)
    filter_data = [row for row in data if row['Embarked'].upper() in ["Q", "C", "S"]]


result = {}
analyze_port_class = {}

for info in filter_data:
    port = info['Embarked']
    surv = info['Survived']
    p_class = info['Pclass']

    result.setdefault(port, [0, 0])
    if surv:
        result[port][int(surv)] += 1

        if p_class:
            analyze_port_class.setdefault(port, {})
            analyze_port_class[port].setdefault(p_class, 0)
            analyze_port_class[port][p_class] += 1

sorted_result = dict(sorted(result.items(), key=lambda item: item[0]))

for people in sorted_result.values():
    print(f'{people[1] / sum(people):.2f}', end=" ")
print()
pprint(analyze_port_class)