n = int(input("Enter a number: "))

answer = []

for i in range(1, n + 1):

    if i % 3 == 0 and i % 5 == 0:
        answer.append("FizzBuzz")

    elif i % 3 == 0:
        answer.append("Fizz")

    elif i % 5 == 0:
        answer.append("Buzz")

    else:
        answer.append(str(i))

print(answer)

#In a learning app dashboard, the backend generates labels for 
#steps 1 to n: “FizzBuzz” (÷3 and ÷5), “Fizz” (÷3), “Buzz” (÷5), else the number as a string. These labels are shown in the UI. 