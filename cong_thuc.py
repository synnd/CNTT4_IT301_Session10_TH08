
import timeit


OPS = ("+", "-", "*", "/")
INVALID = "Biểu thức không hợp lệ"
DIV_ZERO = "Không chia được cho 0"


def to_tokens(text, price):
    """Chuyển công thức thành danh sách số và toán tử."""
    parts = text.split()

    if not parts:
        raise ValueError(INVALID)

    tokens = []

    for part in parts:
        if part == "gia":
            tokens.append(price)
        elif part.isdigit():
            tokens.append(int(part))
        elif part in OPS:
            tokens.append(part)
        else:
            raise ValueError(INVALID)

    return tokens


def apply(op, a, b):
    """Thực hiện phép tính a op b."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b

    if b == 0:
        raise ValueError(DIV_ZERO)

    return a // b


def eval_v1(text, price):
    """Giải pháp 1: liên tục tìm toán tử và rút gọn danh sách."""

    if type(price) is not int or price < 0:
        raise ValueError(INVALID)

    tokens = to_tokens(text, price)

    while True:
        found = False

        for i in range(len(tokens)):
            if tokens[i] in OPS:
                found = True

                # Toán tử phải có đủ hai toán hạng phía trước
                if i < 2:
                    raise ValueError(INVALID)

                a = tokens[i - 2]
                b = tokens[i - 1]
                op = tokens[i]

                # Tính và thay 3 phần tử bằng kết quả
                result = apply(op, a, b)

                tokens = tokens[:i - 2] + [result] + tokens[i + 1:]
                break

        if not found:
            break

    if len(tokens) != 1 or type(tokens[0]) is not int:
        raise ValueError(INVALID)

    return tokens[0]


def eval_v2(text, price):
    """Giải pháp 2: sử dụng Stack."""

    if type(price) is not int or price < 0:
        raise ValueError(INVALID)

    tokens = to_tokens(text, price)
    stack = []

    for token in tokens:

        if token not in OPS:
            stack.append(token)

        else:
            if len(stack) < 2:
                raise ValueError(INVALID)

            b = stack.pop()
            a = stack.pop()

            result = apply(token, a, b)
            stack.append(result)

    if len(stack) != 1:
        raise ValueError(INVALID)

    return stack[0]


class Shop:
    """Quản lý sản phẩm và công thức khuyến mãi."""

    def __init__(self):
        self.products = [
            ("SP01", "Áo thun", 250000),
            ("SP02", "Quần jean", 480000),
            ("SP03", "Mũ lưỡi trai", 120000)
        ]

        self.formula = "gia"


def money(value):
    """Định dạng tiền."""
    return ("-" if value < 0 else "") + f"{abs(value):,}".replace(",", ".") + "đ"


def set_formula(shop, text):
    """Kiểm tra công thức trước khi áp dụng."""

    formula = " ".join(text.split())

    # Kiểm tra tất cả sản phẩm trước khi thay đổi công thức
    for code, name, price in shop.products:
        result = eval_v2(formula, price)

        if result < 0:
            raise ValueError(
                f"Giá sau khuyến mãi của {code} bị âm"
            )

    # Chỉ cập nhật khi tất cả sản phẩm hợp lệ
    shop.formula = formula

    return formula


def promo_prices(shop):
    """Tính giá khuyến mãi cho tất cả sản phẩm."""

    result = []

    for code, name, price in shop.products:
        promo = eval_v2(shop.formula, price)

        result.append((code, name, price, promo))

    return result


def benchmark(sizes):
    """So sánh thời gian chạy hai giải pháp."""

    results = []

    for n in sizes:
        formula = "gia" + " 1 +" * n

        time1 = timeit.timeit(
            lambda: eval_v1(formula, 100),
            number=1
        ) * 1000

        time2 = timeit.timeit(
            lambda: eval_v2(formula, 100),
            number=1
        ) * 1000

        results.append((n, time1, time2))

    return results
