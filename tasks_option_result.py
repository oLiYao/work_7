class Some:
    def __init__(self, value):
        self.value = value

    def map(self, func):
        return Some(func(self.value))


class Nothing:
    def map(self, func):
        return self


class Ok:
    def __init__(self, value):
        self.value = value

    def map(self, func):
        return Ok(func(self.value))

    def flat_map(self, func):
        return func(self.value)


class Error:
    def __init__(self, message):
        self.message = message

    def map(self, func):
        return self

    def flat_map(self, func):
        return self


# Завдання 1
def divide(a, b):
    return a / b


# Завдання 1 (try/except)
def divide_safe(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


# Завдання 2
def safe_divide_tuple(a, b):
    if b == 0:
        return ("error", "division by zero")
    return ("ok", a / b)


# Завдання 4 + 6 (Option)
def safe_divide_option(a, b):
    if b == 0:
        return Nothing()
    return Some(a / b)


# Завдання 8 + 11 (Result)
def safe_divide_result(a, b):
    if b == 0:
        return Error("division by zero")
    return Ok(a / b)


def safe_pipeline(x):
    return (
        safe_divide_result(x, 2)
        .map(lambda value: value + 10)
        .flat_map(lambda value: safe_divide_result(value, 0))
    )


# Завдання 12
def parse_int(value):
    return Ok(int(value)) if value.isdigit() else Error("invalid int")


def validate_age(age):
    return Ok(age) if age > 18 else Error("too young")


# Завдання 13
def read_file(name):
    if name == "file.txt":
        return Ok("file content")
    return Error("file not found")


# Завдання 14
def validate_user(user):
    errors = []

    if not user["name"]:
        errors.append("name empty")

    if user["age"] < 18:
        errors.append("age < 18")

    return errors if errors else ["ok"]


# Завдання 15
transactions = [
    {"amount": "100"},
    {"amount": "abc"},
    {"amount": "200"},
]


def parse_amount(t):
    return Ok(int(t["amount"])) if t["amount"].isdigit() else Error("invalid")


def validate_positive(x):
    return Ok(x) if x > 0 else Error("not positive")


def process(transactions_list):
    results = []

    for transaction in transactions_list:
        result = parse_amount(transaction).flat_map(validate_positive)
        results.append(result)

    valid = [item.value for item in results if isinstance(item, Ok)]
    errors = [item.message for item in results if isinstance(item, Error)]

    return sum(valid), errors


if __name__ == "__main__":
    print("=== Завдання 1 ===")
    try:
        print(divide(10, 0))
    except ZeroDivisionError:
        print("ZeroDivisionError")
    print("divide_safe(10, 0) ->", divide_safe(10, 0))

    print("\n=== Завдання 2 ===")
    print("safe_divide_tuple(10, 2) ->", safe_divide_tuple(10, 2))
    print("safe_divide_tuple(10, 0) ->", safe_divide_tuple(10, 0))

    print("\n=== Завдання 6 ===")
    option_result = (
        safe_divide_option(10, 1)
        .map(lambda x: x * 2)
        .map(lambda x: x + 5)
    )
    if isinstance(option_result, Some):
        print("Option chain value ->", option_result.value)  # 25
    else:
        print("Option chain -> Nothing")

    print("\n=== Завдання 11 ===")
    pipeline_result = safe_pipeline(20)
    if isinstance(pipeline_result, Error):
        print('safe_pipeline(20) -> Error("division by zero")')
    else:
        print("safe_pipeline(20) ->", pipeline_result.value)

    print("\n=== Завдання 12 ===")
    user = {"age": "25"}
    user_result = parse_int(user["age"]).flat_map(validate_age)
    if isinstance(user_result, Ok):
        print("user age is valid ->", user_result.value)
    else:
        print("user validation error ->", user_result.message)

    print("\n=== Завдання 13 ===")
    file_result = read_file("file.txt")
    if isinstance(file_result, Ok):
        print("read_file('file.txt') ->", file_result.value)
    else:
        print("read_file('file.txt') error ->", file_result.message)

    print("\n=== Завдання 14 ===")
    print(validate_user({"name": "", "age": 17}))
    print(validate_user({"name": "Anna", "age": 20}))

    print("\n=== Завдання 15 ===")
    print(process(transactions))
