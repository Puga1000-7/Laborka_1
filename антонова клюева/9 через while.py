print("введите количество чисел:")
n = int(input())
min_num = 501
count = 0 #cчетчик обработанных чисел
while count < n:
    num = int(input())
    if num % 3 == 0 and num < min_num:
        min_num = num
    count += 1
if min_num == 501:
    print("нет подходящего числа")
else:
    print(min_num)
