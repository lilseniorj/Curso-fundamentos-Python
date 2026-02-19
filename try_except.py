try:
  numero = 10 / 0
except ZeroDivisionError:
  print("Cant divide by zero")

x = 1

try:
  print(x)
except NameError:
  print("Variable x is not defined")
finally:
  print("This will be executed whether or not the block is successful")