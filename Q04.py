"""Assignment 4 - Question 4: Demonstrate type conversion using int(), float() and str()."""

val_str = "42"
val_float_str = "3.75"
num = 150

converted_int = int(val_str)
converted_float = float(val_float_str)
converted_str = str(num)

print(f"int('{val_str}') = {converted_int} ({type(converted_int).__name__})")
print(f"float('{val_float_str}') = {converted_float} ({type(converted_float).__name__})")
print(f"str({num}) = {converted_str!r} ({type(converted_str).__name__})")
