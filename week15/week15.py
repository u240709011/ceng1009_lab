# def divide(a, b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("Sonuç:", result)
#     except ZeroDivisionError:
#         print("Sıfıra bölünemez!")
#         print("Bitti")
# divide(10, 4)
# divide(5, 0)

#
# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print(n,"is not a positive integer")
#         except ValueError:
#             print(text,"is not an integer,try again!")
# number = readposint()
# print("The number you entered is",number)

# def calculate (text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Wrong statement"
#     op=parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result= a + b
#         elif op == "-":
#             result= a - b
#         elif op == "*":
#             result= a * b
#         elif op == "/":
#             result= a / b
#         else:
#             return "Unknown proccesor."
#     except ValueError:
#         return "Not a number."
#     except ZeroDivisionError:
#         return "You can't divide by zero."
#     return result
# while True:
#     text = input("Operation (To quit press q): ")
#     if text == "q":
#         break
#     print(calculate(text))

# def process(data, index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Geçersiz indeks")
#     except ZeroDivisionError:
#         print("Sıfıra bölme")
#     else:
#         print("Sonuç:", result)
#     finally:
#         print("İşlem tamam")
# nums = [4, 0, 5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)

# def totalcost(prices,cart):
#     total = 0
#     for item,quantity in  cart.items():
#         try:
#             quantity =int(quantity)
#             total += quantity * prices[item]
#         except ValueError:
#             print(f"Invalid quantity for {item}.Skiping item.")
#         except KeyError:
#             print(f"{item} iss not in the price list. Skipping item.")
#     return total
#
# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut":"1"}
# print(totalcost(prices, cart))


# def c(x):
#     print("c başladı")
#     result = 10 // x
#     print("c bitti")
#     return result
# def b(x):
#     print("b başladı")
#     value = c(x)
#     print("b bitti")
#     return value
# def a(x):
#     try:
#         print("a başladı")
#         v = b(x)
#         print("Sonuç:", v)
#     except ZeroDivisionError:
#         print("a hatayı yakaladı")
#         print("a bitti")
# a(2)
# print("---")
# a(0)

