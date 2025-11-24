
total_days = int(input("Total working days: "))
absent_days = int(input("Days absent: "))


attended = total_days - absent_days
percentage = (attended / total_days) * 100

print("Attendance:", percentage)


if percentage < 75:
    print("Not allowed in exam")
else:
    print("Allowed in exam")
