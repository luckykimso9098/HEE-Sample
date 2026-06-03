def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a / b

def modulo(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a % b

def main():
    print("=== 간단한 계산기 ===")
    print("연산자: + - * / %  |  종료: q")

    while True:
        expr = input("\n계산식 입력 (예: 3 + 4): ").strip()
        if expr.lower() == 'q':
            print("종료합니다.")
            break

        parts = expr.split()
        if len(parts) != 3:
            print("올바른 형식으로 입력하세요. 예: 3 + 4")
            continue

        try:
            a, op, b = float(parts[0]), parts[1], float(parts[2])
        except ValueError:
            print("숫자를 올바르게 입력하세요.")
            continue

        try:
            if op == '+':
                result = add(a, b)
            elif op == '-':
                result = subtract(a, b)
            elif op == '*':
                result = multiply(a, b)
            elif op == '/':
                result = divide(a, b)
            elif op == '%':
                result = modulo(a, b)
            else:
                print(f"지원하지 않는 연산자: {op}")
                continue

            print(f"결과: {result}")
        except ValueError as e:
            print(f"오류: {e}")

if __name__ == "__main__":
    main()
