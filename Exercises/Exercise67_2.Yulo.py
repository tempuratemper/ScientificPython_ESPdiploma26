# Exercise 2:
#   Create your own class for complex numbers. Make sure all the arithmetic operations work and that you can print it.

# code borrowed from https://github.com/ManishaRikkula/Python_Assignment_Codes/blob/main/Assignment%202%20Solution%20file%20.py

class complexnumber:
  def __init__(self, real, imag):
    self.real = real
    self.imag = imag

  def __add__(self, other):
    return complexnumber(self.real + other.real, self.imag + other.imag)

  def __sub__(self, other):
    return complexnumber(self.real - other.real, self.imag - other.imag)

  def __mul__(self, other):
    real_part = self.real * other.real - self.imag * other.imag
    imag_part = self.real * other.imag + self.imag * other.real
    return complexnumber(real_part, imag_part)

  def __truediv__(self, other):
    denom = other.real ** 2 + other.imag ** 2
    real_part = (self.real * other.real + self.imag * other.imag) / denom
    imag_part = (self.imag * other.real - self.real * other.imag) / denom
    return complexnumber(real_part, imag_part)

  def __str__(self):
    if self.imag >= 0:
      return f"{self.real} + {self.imag}i"
    else:
      return f"{self.real} - {-self.imag}i"

# Example usage:
c1 = complexnumber(8, 11)
c2 = complexnumber(9, 24)

print("Our first complex number is:", c1)  # Output: 8 + 11i
print("Our second complex number is:", c2)  # Output: 9 + 24i

print("The sum of our two complex numbers is:", c1 + c2)  # Output: 17 + 35i
print("The difference of our two complex numbers is:", c1 - c2)  # Output: -1 - 13i
print("The product of our two complex numbers is:", c1 * c2)  # Output: -192 + 291i
print("The quotient of our two complex numbers is:", c1 / c2)  # Output: 0.5114155251141552 - 0.1415525114155251i