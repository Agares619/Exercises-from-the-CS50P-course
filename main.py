import math


def solve_quadratic(a, b, c):
    if a == 0:
        if b == 0:
            if c == 0:
                return "Бесконечно много решений"
            return "Нет решений"
        return f"Линейное уравнение, корень: x = {-c / b}"

    discriminant = b * b - 4 * a * c

    if discriminant > 0:
        root1 = (-b + math.sqrt(discriminant)) / (2 * a)
        root2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return f"Два корня: x1 = {root1}, x2 = {root2}"
    if discriminant == 0:
        root = -b / (2 * a)
        return f"Один корень: x = {root}"
    return "Нет действительных корней"


def read_coefficient(name):
    while True:
        value = input(f"Введите коэффициент {name}: ").strip().replace(",", ".")
        try:
            return float(value)
        except ValueError:
            print("Ошибка: введите число.")


def main():
    print("Решение квадратного уравнения a*x^2 + b*x + c = 0")
    a = read_coefficient("a")
    b = read_coefficient("b")
    c = read_coefficient("c")

    if a != 0:
        discriminant = b * b - 4 * a * c
        print(f"Дискриминант D = {discriminant}")
    print(solve_quadratic(a, b, c))


if __name__ == "__main__":
    main()
