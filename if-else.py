# decibels = 90

# if decibels > 89:
#     print("Warning: Loud Environment!")
# else:
#     print("Noise levels acceptable.")

# score = int(input("What did you score? "))

# if score >= 60:
#     print("PASSED!")
# else:
#     print("Sorry, try again!")

# test_score = 95

# if test_score >= 90:
#     print("A")
# elif test_score >= 80:
#     print("B")
# elif test_score >= 70:
#     print("C")
# elif test_score >= 60:
#     print("D")
# else:
#     print("F")

##Challenge: Wi-Fi Signal

signal = int(input("How many bars do you have? ")) # out of 5 bars

if signal == 0:
    print("50% off, sorry about the Wi-Fi!")
elif signal == 1 or signal == 2:
    print("25% off")
elif signal == 3 or signal == 4:
    print("10% off")
else:
    print("Full bars, no discount today!")
