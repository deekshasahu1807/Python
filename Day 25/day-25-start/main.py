# data = []
# with open("weather_data.csv") as file:
#     weather_data = file.readlines()
#     print(weather_data)
#     for w_data in weather_data:
#         stripped_data = w_data.strip("\n")
#         data.append(stripped_data.split(","))
#
# print(data)

# import csv
#
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temps = []
#     for row in data:
#         if row[1] != 'temp':
#             temps.append(int(row[1]))
#
#     print("Temperatures: ", temps)

import pandas

data = pandas.read_csv("weather_data.csv")

print(data['temp'])