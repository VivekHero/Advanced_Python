no_of_days = int(input("Enter the number of days in the month: "))
start_day = int(input("Enter start day of month: "))
days = ['M','T','W','T','F','S','S']

for day in days:
    print(f"{day:^3}", end = '')
print()

for i in range(start_day):
    print(f"{'':^3}", end = '')


for day in range(1, no_of_days + 1):
    print(f'{day:^3}', end = '')
    if (day + start_day)%7 == 0:
        print()
