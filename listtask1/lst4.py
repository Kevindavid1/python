def multiplication_table(number, limit):
    table = [number * i for i in range(1, limit + 1)]
    return table
num = int(input("enter the value:"))
times =int(input("enter how many times:"))
table_list = multiplication_table(num, times)
print(f"Multiplication table of {num}:", table_list)
