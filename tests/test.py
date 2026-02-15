from model.predict import predict_strength


while True:
    password = input("Enter password: ")
    result = predict_strength(password)
    print(result)

'''
#Strong : Manas@12345
            Length = 11 → +18
            has_lower = yes → +8
            has_upper = yes → +10
            has_digit = yes → +10
            has_special = yes → +15
            entropy = 72 → +25
        Total = 18 + 8 + 10 + 10 + 15 + 25 = 86
'''