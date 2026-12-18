# with open("studentdata.txt", "r") as file:
#     for line in file:
#         data = line.split()
#
#         name = data[0]
#         grades = [float(grade) for grade in data[1:]]
#
#         average = sum(grades) / len(grades)
#
#         print(name, "Average Grade:", round(average, 2))
#
#
#
#
# with open("studentdata.txt", "r") as file:
#     for line in file:
#         data = line.split()
#
#         name = data[0]
#         grades = [float(grade) for grade in data[1:]]
#
#         minimum = min(grades)
#         maximum = max(grades)
#
#         print("Student:", name)
#         print("Minimum Score:", minimum)
#         print("Maximum Score:", maximum)
#         print()
#


# import turtle
#
# # Create the turtle
# t = turtle.Turtle()
# t.speed(0)

# with open("mystery.txt", "r") as file:
#     for line in file:
#         command = line.strip()
#
#         if command == "UP":
#             t.penup()
#
#         elif command == "DOWN":
#             t.pendown()
#
#         else:
#             coordinates = command.split()
#             x = int(coordinates[0])
#             y = int(coordinates[1])
#
#             t.goto(x, y)
#
# turtle.done()


# with open("numbers.txt", "w") as file:
#     for i in range(5):
#         number = input("Enter a number: ")
#         file.write(number + "\n")
#
# total = 0
#
# with open("numbers.txt", "r") as file:
#     for line in file:
#         total += float(line.strip())
#
# print("The sum of the 5 numbers is:", total)



# count = 0
#
# with open("python_text.txt", "r") as file:
#     for line in file:
#         words = line.split()
#
#         for word in words:
#             if word == "Python":
#                 count += 1
#
# print("The word Python appears", count, "times.")



#
#
# infile = open("students.txt", "r")
# names = []
# for line in infile:
#     name =line.strip()
#     if name != "":
#         names.append(name)
# infile.close()
# names.sort()
# outfile = open("sorted_students.txt", "w")
# for name in names:
#     outfile.write(name + "\n")
# outfile.close()
#
# print("sorted:", names)
# print("Saved to sorted_students.txt")

# def remove_blank_lines(source,destination):
#     infile = open(source,'r')
#     outfile = open(destination,'w')
#     kept=0
#     for line in infile:
#         if line.strip()!="":
#             outfile.write(line)
#             kept+=1
#     infile.close()
#     outfile.close()
#     return kept
# lines_kept =remove_blank_lines("messy.txt","clean.txt")
# print(lines_kept)
# check = open("clean.txt","r")
# print(check.read())
# check.close()

#
# def filter_even(filename):
#     with open(filename, 'r') as file:
#         for line in file:
#             for item in line.split():
#                 number = int(item)
#                 if number % 2 == 0:
#                     print(number)
#
# filter_even("values.txt")