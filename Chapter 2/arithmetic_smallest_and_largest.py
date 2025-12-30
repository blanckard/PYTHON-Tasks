number1 = float(input('enter the first integer:'))
number2 = float(input('enter the second integer:'))
number3 = float(input('enter the third integer:'))

smallest_number = number1

if number2 < smallest_number:
	smallest_number = number2
if number3 < smallest_number:
	smallest_number = number3

largest_number = number1

if number2 > largest_number:
	largest_number = number2
if number3 > largest_number:
	largest_number = number3

print('the sum is:', number1 + number2 + number3)
print('the average is:', (number1 + number2 + number3) / 3)
print('the product is:', number1 * number2 * number3)
print('the smallest number is:', smallest_number)
print('the largest number is:', largest_number)