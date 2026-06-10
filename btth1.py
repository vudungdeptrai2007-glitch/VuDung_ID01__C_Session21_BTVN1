import logging
import os


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Raised when transaction amount is invalid."""


class InsufficientBalanceError(Exception):
    """Raised when balance is insufficient."""


class Wallet:
    """Represent a MoMo wallet."""

    def __init__(self):
        """Initialize wallet balance."""
        self.balance = 0

    def deposit(self, amount):
        """Deposit money into wallet."""
        if amount <= 0:
            raise InvalidAmountError(amount)

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. Current Balance: %s",
            amount,
            self.balance
        )

    def transfer(self, phone, amount):
        """Transfer money to another account."""
        if amount <= 0:
            raise InvalidAmountError(amount)

        if amount > self.balance:
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(
                "High value transaction detected: %s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. Current Balance: %s",
            amount,
            phone,
            self.balance
        )

    def get_balance(self):
        """Return current balance."""
        logging.info(
            "Balance checked. Current Balance: %s",
            self.balance
        )

        return self.balance


def format_money(amount):
    """Format VND display."""
    return f"{amount:,}"


def read_logs():
    """Display last five log entries."""
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")

    if not os.path.exists("momo_transactions.log"):
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        logs = file.readlines()

    if not logs:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    for index, log in enumerate(logs[-5:], start=1):
        print(f"{index}. {log.strip()}")


def deposit_menu(wallet):
    """Handle deposit menu."""
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(
                input("Nhập số tiền cần nạp: ")
            )

            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: "
                f"+{format_money(amount)} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{format_money(wallet.balance)} VND"
            )

            break

        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

            logging.error(
                "ValueError: Invalid numeric input "
                "for deposit."
            )

        except InvalidAmountError as error:
            print(
                "Lỗi: Số tiền giao dịch "
                "phải lớn hơn 0."
            )

            logging.error(
                "InvalidAmountError: "
                "Attempted to process %s VND.",
                error
            )


def transfer_menu(wallet):
    """Handle transfer menu."""
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not (
        phone.isdigit() and len(phone) == 10
    ):
        print(
            "Lỗi: Số điện thoại phải gồm 10 chữ số."
        )
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"số điện thoại {phone}."
        )

        print(
            f"Số tiền đã chuyển: "
            f"{format_money(amount)} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{format_money(wallet.balance)} VND"
        )

    except ValueError:
        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

        logging.error(
            "ValueError: Invalid numeric input "
            "for transfer."
        )

    except InvalidAmountError as error:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

        logging.error(
            "InvalidAmountError: "
            "Attempted to process %s VND.",
            error
        )

    except InsufficientBalanceError:
        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{format_money(wallet.balance)} VND"
        )

        logging.error(
            "InsufficientBalanceError: "
            "Attempted to transfer %s VND "
            "with balance %s VND.",
            amount,
            wallet.balance
        )


def display_balance(wallet):
    """Display wallet balance."""
    balance = wallet.get_balance()

    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(
        f"Số dư hiện tại: "
        f"{format_money(balance)} VND"
    )


def display_menu():
    """Display main menu."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("====================================")


def main():
    """Program entry point."""
    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        match choice:
            case "1":
                deposit_menu(wallet)

            case "2":
                transfer_menu(wallet)

            case "3":
                read_logs()

            case "4":
                display_balance(wallet)

            case "5":
                print(
                    "\nCảm ơn bạn đã sử dụng dịch vụ."
                )

                logging.info("System shutdown")

                break

            case _:
                print(
                    "Lựa chọn không hợp lệ."
                )


if __name__ == "__main__":
    main()