Opr=input("Operation (+, -, *, /): ")
first=input("First number: ")
second=input("Second number: ")
if Opr=="+":
    print(int(first)+int(second))
elif Opr=="-":
    print(int(first)-int(second))
elif Opr=="*":
    print(int(first)*int(second))
elif Opr=="/":
    print(int(first)/int(second))
else:    print("""Invalid operation
Please choose one of the following: (+, -, *, /)""")