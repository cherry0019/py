import json
import csv
file_path="C:\\Users\\ASUS\\OneDrive\\Desktop\\output.csv"
#.txt
# with open(file_path,'r') as cry:
#     file= cry.read()
#     print(file)

#.json

# with open(file_path,'r') as cry:
#     file=json.load(cry)
#     print(file["name"])

#.csv

with open(file_path,'r') as cry:
    file= csv.reader(cry)
    for i in file:
     print(i)