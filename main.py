#1-misol
roy = [1, 2, 3, 4, 5, 6, 7, 8]
print(roy)

roy2 = list(filter(lambda el: el % 2 == 0, roy))
print(roy2)

#2-misol
roy = [10, 15, 20, 25, 30]
print(roy)

roy2 = list(filter(lambda el: el % 2 != 0, roy))
print(roy2)

#3-misol
roy = [-5, 3, -2, 7, -1, 0, 9]
print(roy)

roy2 = list(filter(lambda el: el > 0, roy))
print(roy2)

#4-misol
roy = [4, -3, 0, -7, 8, -1]
print(roy)

roy2 = list(filter(lambda el: el < 0, roy))
print(roy2)

#5-misol
roy = [-2, 0, 5, 8, -1]
print(roy)

roy2 = list(filter(lambda el: el > 0, roy))
print(roy2)

#6-misol
roy = [1, 6, 3, 8, 2, 10]
print(roy)

roy2 = list(filter(lambda el: el > 5, roy))
print(roy2)

#7-misol
roy = [12, 5, 7, 20, 3, 15]
print(roy)

roy2 = list(filter(lambda el: el < 10, roy))
print(roy2)

#8-misol
roy = [3, 5, 9, 10, 12, 14]
print(roy)

roy2 = list(filter(lambda el: el % 3 == 0, roy))
print(roy2)

#9-misol
roy = [6, 8, 12, 15, 18, 20]
print(roy)

roy2 = list(filter(lambda el: el % 2 == 0 and el % 3 == 0, roy))
print(roy2)

#10-misol
roy = [0, 1, 2, 0, 3, 0, 4]
print(roy)

roy2 = list(filter(lambda el: el != 0, roy))
print(roy2)
