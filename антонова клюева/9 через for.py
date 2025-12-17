n = int(input("введите количество чисел:"))
min_num = 501
for i in range(n):
    num = int(input())
    if 1 <= num <= 500  and num % 3 == 0:
        if num < min_num:
            min_num = num
if min_num = 501:
    print("нет подходящего числа")
else:
    print(min_num)