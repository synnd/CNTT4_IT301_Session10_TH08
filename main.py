
from cong_thuc import (
    Shop, money, eval_v1, eval_v2,
    set_formula, promo_prices, benchmark
)

SIZES = (1000, 2000, 4000)


def show_menu():
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    shop = Shop()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                print("Công thức:", shop.formula)

                for code, name, price, promo in promo_prices(shop):
                    print(
                        f"{code} | {name} | "
                        f"{money(price)} -> {money(promo)}"
                    )

            elif choice == "2":
                text = input("Công thức: ")

                formula = set_formula(shop, text)

                print("Đã áp dụng:", formula)

            elif choice == "3":
                text = input("Công thức: ")

                price_text = input("Giá gốc: ").strip()

                if not price_text.isdigit():
                    raise ValueError("Giá gốc phải là số nguyên không âm")

                price = int(price_text)

                print("1. Giải pháp 1")
                print("2. Giải pháp 2")

                method = input("Chọn giải pháp (1-2): ").strip()

                if method == "1":
                    result = eval_v1(text, price)
                elif method == "2":
                    result = eval_v2(text, price)
                else:
                    raise ValueError("Lựa chọn giải pháp không hợp lệ")

                print("Giá sau khuyến mãi:", money(result))

            elif choice == "4":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

                for n, ms1, ms2 in benchmark(SIZES):
                    print(f"{n} | {ms1:.1f} | {ms2:.1f}")

            elif choice == "5":
                print("Đã thoát chương trình.")
                break

            else:
                raise ValueError("Lựa chọn không hợp lệ")

        except ValueError as e:
            print("Lỗi:", e)


if __name__ == "__main__":
    main()
