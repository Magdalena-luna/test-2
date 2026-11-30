print("Enter a date: ")
date = int(input())
start_date = ()
if (date[0:1] >= 31 ):
    date[0:4] = start_date
    date[4:8] = date[0:4]
    start_date = date[4:8]
    print(date)
else:
    print()