number = int(input("Enter a number: "))
if number == 0:
    count = 1
else:
    count = 0
    temp_num = abs(number)
    
    while temp_num > 0:
        temp_num //= 10
        count += 1
print(f"Total digits: {count}")