import pandas
# Iterate panda DataFrames

student_dict = {
    "student": ["Aaru", "Gunnu", "Manvik"],
    "score": [90, 62, 54],
}

student_dict_data = pandas.DataFrame(student_dict)
# print(student_dict_data)

# Loop through a data frames using dictionary comprehension
# for (key,value) in student_dict.items():
#     print(key) # This is going to give the heading
#     print(value) # This is going to give the values

# Loop through the rows of the data frames
for (index, row) in student_dict_data.iterrows():
    if row.student == "Aaru":
        print(f"Index: {index}")
        print(f"Row: {row.student} - {row.score}") # Each of this row has a panda series object
