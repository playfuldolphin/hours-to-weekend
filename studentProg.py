# Hours to Weekend - Noah Wilson
# Asks the user for the number of hours until the weekend,
# then prints out the number of full days and leftover hours

hours = int(input("Enter number of hours: "))
days = hours // 24
leftover = hours % 24

print("Days:", days)
print("Hours:", leftover)
