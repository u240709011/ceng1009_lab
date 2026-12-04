# list1=[1,2,3,4]
# list2=["Red","Green","Black"]
# list3=list1+list2
# print(list3)
from unittest import result


# lista=[1,2,3,4,5]
# listb=[3,4,5,6,7]
# for num in lista:
#     if num in listb:
#         print(num)
#     continue

# list_1=[1,2,3,2,1]
# if list_1==list_1[::-1]:
#     print("Palindrome")
# else:
#     print("Not Palindrome")

# def second_largest(data):
#     max_num = max(data)
#     new_list = []
#     for num in data:
#         if num != max_num:
#             new_list.append(num)
#     return max(new_list)
# data = [1, 2, 3, 4, 8, 5, 6, 7, 9]
# print(second_largest(data))

# def filter_range(list):
#     return [i for i in list if i >= 10 and i <= 50]
# print(filter_range([1,2,3,4,5]))
# print(filter_range([10,20,30,40,50]))
#
# def interleaveStrings(str1, str2):
#     result =''
#     for x in range(len(str1)):
#         result += str1[x]+str2[x]
#     return result

# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n
# print(isStrong(145))

passed=0
failed=0
total=0
count=0
score = int(input("Enter score: "))
while score!=-1:
    if score>=60:
        passed+=1
    else:
        failed+=1
    total+=score
    count+=1
    score = int(input("Enter score: "))
print("Passed: ",passed)
print("Failed: ",failed)
if count==0:
    print("No scores entered")
else:
    print("Avarage:",total/count)
