numberTicket = input("Введите номер вашего билета: ")

sum1 = int(numberTicket[0]) + int(numberTicket[1]) + int(numberTicket[2])
sum2 = int(numberTicket[3]) + int(numberTicket[4]) + int(numberTicket[5])

if sum1 == sum2:
    print("Счастливый билет!")
else:
    print("Обычный билет.")
