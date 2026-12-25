import csv
from pathlib import Path

# with open("myfile.txt", "w") as file:
#     file.write("Hello, World!\n")
#     file.write("This is a test file.\n")
#     file.write("It contains multiple lines of text.\n")


# with open("myfile.txt", "r") as file:
#     content = file.read()
#     print(content)


# working try exceptions
# try:
#     with open("testfile.txt", "r") as file:
#         for line in file:
#             print(line.strip())
# # except FileNotFoundError:
# #     print("File 'testfile.txt' not found. Please check the file path and try again.")
# except Exception as e:
#     print(f"An error occurred: {e}")

# # working with csv files

# with open("data.csv", "r", newline="") as csvfile:
#     reader = csv.reader(csvfile)
#     next(reader)  # Skip the header row
#     for row in reader:
#         print(row)

# with open("data.csv", "r", newline="") as csvfile:
#     reader = csv.DictReader(csvfile)
#     for row in reader:
#         # print(f"Name: {row['name']}, Age: {row['Age']}, City: {row['City']}")
#         print(f"{row['name']} is from {row['location']}")   


# write data to csv

# data = [
#     ["Jamiane Laux", 39, "Ede"],
#     ["Royce Kim", 32, "Lagos"],
#     ["Kate Ray", 40, "Abu
# ja"],
#     ["Vic Jay", 39, "Kano"]
]

# with open("output.csv", 'w', newline="") as file:
#     writer = csv.writer(file)
    # writer.writerows(data)
    
    


