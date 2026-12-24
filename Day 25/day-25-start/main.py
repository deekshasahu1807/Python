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

# data = pandas.read_csv("weather_data.csv")
# In data, the complete csv is a data frame and each column is a series;
# For example: day, temp & condition are a separate series and all together is called data frames
# Print temperature column
# print(data['temp'])
# print(type(data['temp']))
# print(type(data))

# Print data in dictionary form
# print(data.to_dict())

# temp_list = data["temp"].tolist()
# print(temp_list)

# Get average of temperature
# print(sum(temp_list) / len(temp_list))

# Get average of temperature using mean()
# print(data['temp'].mean())

# Get max temp
# print(data['temp'].max())

# Get conditions data
# print(data.condition)

#  Get row data
# print(data[data.day == 'Monday'])

#  Get row with max temp
# print(data[data.temp == data.temp.max()])

# Get monday temp & convert it into Fahrenheit
# monday = data[data.day == "Monday"]
# print(monday.temp)
#
# def celsius_to_fahrenheit(celsius):
#     return (celsius * 9/5) + 32
#
# print(celsius_to_fahrenheit(monday.temp))

# Create a data frame from scratch
# data_dict = {
#     'Students': ["Bhavesh", "Deeksha", "Manvik"],
#     'Scores': [76, 65, 58]
# }
#
# student_data = pandas.DataFrame(data_dict)
# student_data.to_csv("student_data.csv")
# print(student_data)

data_central_park_2018 = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
gray_fur = len(data_central_park_2018[data_central_park_2018["Primary Fur Color"] == "Gray"])
black_fur = len(data_central_park_2018[data_central_park_2018["Primary Fur Color"] == "Black"])
cinnamon_fur = len(data_central_park_2018[data_central_park_2018["Primary Fur Color"] == "Cinnamon"])


squirrel_data_dic = {
    "Fur Color": ['grey', 'red', 'black'],
    "Count": [gray_fur, cinnamon_fur, black_fur],
}

new_squirrel_data = pandas.DataFrame(squirrel_data_dic)
new_squirrel_data.to_csv("squirrel_count.csv")
print(new_squirrel_data)


