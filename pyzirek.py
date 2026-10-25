array = [44, 435, 32, 22, 1, 2, 3] #берет 2 первых числа и сравнивает, самый последний элемент не сравнивается
for n in range(len(array) - 1):
    for m in range(len(array)  - 1 - n):
        if array[m] < array[m + 1]:
            a = array[m]
            array[m] = array[m + 1]
            array[m + 1] = a #добавлена строка для завершения обмена
    print(array)