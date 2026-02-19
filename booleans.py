v = True
f = False

print(v)
print(f)

print(5 < 2) # False
print(5 > 2) # True

print(type(v)) # <class 'bool'>

print(bool("Hello world")) # True
print(bool("")) # False


# True

print(bool("acb")) # True
print(bool(123)) # True
print(bool(["Apple, Pineapple"])) # True


# False
print(bool("")) # False
print(bool(0)) # False
print(bool([])) # False
print(bool(None)) # False


x = 123
print(isinstance(x, int)) # True