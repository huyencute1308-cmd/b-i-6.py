class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def hien_thi_menu(self):
        print("\n===== CHƯƠNG TRÌNH ATM =====")
        print("1. Xem số dư")
        print("2. Gửi tiền")
        print("3. Rút tiền")
        print("4. Thoát")

    def xem_so_du(self):
        print(f"Số dư hiện tại: {self.balance} VND")

    def gui_tien(self, so_tien):
        if so_tien > 0:
            self.balance += so_tien
            print(f"Bạn đã gửi {so_tien} VND")
        else:
            print("Số tiền gửi không hợp lệ!")

    def rut_tien(self, so_tien):
        if so_tien <= 0:
            print("Số tiền rút không hợp lệ!")
        elif so_tien > self.balance:
            print("Không đủ số dư!")
        else:
            self.balance -= so_tien
            print(f"Bạn đã rút {so_tien} VND")


# Chạy chương trình
atm = ATM(100000)

while True:
    atm.hien_thi_menu()
    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        atm.xem_so_du()

    elif choice == "2":
        amount = int(input("Nhập số tiền muốn gửi: "))
        atm.gui_tien(amount)

    elif choice == "3":
        amount = int(input("Nhập số tiền muốn rút: "))
        atm.rut_tien(amount)

    elif choice == "4":
        print("Cám ơn bạn đã sử dụng ATM!")
        break

    else:
        print("Lựa chọn không hợp lệ!")
