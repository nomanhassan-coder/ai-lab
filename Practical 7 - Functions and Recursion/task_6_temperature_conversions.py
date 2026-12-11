def c_to_f(celsius):
    return celsius * 9 / 5 + 32


def f_to_c(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


for celsius in (0, 37, 100):
    fahrenheit = c_to_f(celsius)
    print(f"{celsius} C = {fahrenheit:g} F = {f_to_c(fahrenheit):g} C")
