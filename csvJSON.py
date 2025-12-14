import csv
import json
import os

animals=[
    ['Животное', 'Среда обитания'],
    ['Медведь', 'Лес'],
    ['Дельвин', 'Океан'],
    ['Верблюд', 'Пустыня']
]


with open('animals', 'w', encoding='utf-8', newline='') as file:
    writer=csv.writer(file)  
    writer.writerows(animals)    




csv_conv=[
    ['Имя', 'Возраст'],
    ['Джон', '30'],
    ['Джейн', '28s']
]
 


with open('csv_conv', 'w', encoding='utf-8', newline='') as file:
    writer=csv.writer(file)  
    writer.writerows(csv_conv)   


def convert_csv_to_json(csv_path: str, json_path: str) -> None:
    data = []
    with open(csv_path, 'r',encoding='utf-8') as file:
        csv_reader = csv.DictReader(file) 
        for row in csv_reader:
            data.append(row)
                 

    with open(json_path, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4, ensure_ascii=False)

def convert_json_to_csv(json_path: str, csv_path: str) -> None:
    with open(json_path, 'r', encoding='utf=8') as file:
        data = json.load(file)
    with open(csv_path, 'w', encoding='utf=8', newline='',) as file:
        fieldnames = data[0].keys()
        writer=csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)



convert_csv_to_json('csv_conv', 'json.conv')
convert_json_to_csv('json.conv', 'csv_conv2')