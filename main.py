import logging

from pos_logic import (
    view_menu,
    add_to_order,
    view_order,
    checkout,
    ItemNotFoundError,
    InvalidQuantityError,
    DRINK_MENU
)


def display_menu():
    """Display POS menu."""
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def handle_add_order(order_list):
    """Handle add item."""
    print("\n--- THÊM MÓN VÀO GIỎ ---")

    drink_code = input(
        "Nhập mã đồ uống: "
    )

    try:
        quantity = int(
            input("Nhập số lượng: ")
        )

        add_to_order(
            order_list,
            drink_code,
            quantity
        )

        code = drink_code.strip().upper()

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[code]['name']} "
            f"vào giỏ hàng."
        )

    except ValueError:
        logging.error(
            "ValueError - Invalid quantity input"
        )

        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

    except ItemNotFoundError:
        logging.warning(
            "ItemNotFoundError - Code: %s",
            drink_code.strip().upper()
        )

        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

    except InvalidQuantityError:
        logging.warning(
            "InvalidQuantityError - Quantity: %s",
            quantity
        )

        print(
            "Số lượng phải lớn hơn 0!"
        )


def main():
    """Program entry point."""
    current_order = []

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            view_menu()

        elif choice == "2":
            handle_add_order(
                current_order
            )

        elif choice == "3":
            view_order(
                current_order
            )

        elif choice == "4":
            checkout(
                current_order
            )

        elif choice == "5":
            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "\nĐã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()