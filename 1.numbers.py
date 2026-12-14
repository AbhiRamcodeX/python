# Numeric data types: int, float, complex

a = 25            # int
b = 3.75          # float
c = 4 + 5j        # complex

print("Values  :", a, b, c)
print("Types   :", type(a), type(b), type(c))

# Type conversion
print("int(b)      =", int(b))
print("float(a)    =", float(a))
print("complex(a)  =", complex(a))

# Useful number functions
print("abs(-12)        =", abs(-12))
print("round(3.14159,2)=", round(3.14159, 2))
print("pow(2, 8)       =", pow(2, 8))
print("divmod(17, 5)   =", divmod(17, 5))

# Complex number parts
print("Real part     :", c.real)
print("Imaginary part:", c.imag)

# Different number systems
n = 45
print("Binary :", bin(n))
print("Octal  :", oct(n))
print("Hex    :", hex(n))
