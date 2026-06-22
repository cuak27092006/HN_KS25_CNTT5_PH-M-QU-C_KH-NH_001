class Player :
    def __init__(self, id ,name ,speed_score ,technique_score ,goal_score ):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score

        self.average_score = 0
        self.performance_type =""

        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        average_score = self.speed_score * 0.3 + self.technique_score * 0.4 + self.goal_score * 0.3
        self.average_score = round(average_score,2)

    def classify_performance(self):
        if self.average_score < 5.0:
            self.performance_type = "Dự bị yếu"
        elif self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif self.average_score < 8.0:
            self.performance_type = "Tốt"
        else:
            self.performance_type = "Ngôi sao"


class PlayerManager:
    def __init__(self):
        self.players = []

    def fino_id(self,id):
        for p in self.players:
            if p.id == id:
                return p
        return None

    def add_player(self):
        while True :
            id = input("Mời bạn nhập vào mã cầu thủ :")

            if not id :
                print("Mã cầu thủ không được để trống!")
                continue

            if self.fino_id(id):
                print("Mã cầu thủ đã tồn tại!")
                continue

            break

        while True :
            name = input("Mời bạn nhập vào tên cầu thủ :")

            if not name :
                print("Tên không được để trống !")
                continue

            break

        while True :
            try:
                speed_score = float(input("Điểm tốc độ :"))

                if speed_score < 0 or speed_score > 10:
                    print("Điểm tốc độ không hợp lệ!")
                    continue

                break

            except ValueError:
                print("Dữ liệu không hợp lệ")

        while True :
            try:
                technique_score = float(input("Điểm kỹ thuật :"))

                if technique_score < 0 or technique_score > 10:
                    print("Điểm kỹ thuật không hợp lệ!")
                    continue

                break

            except ValueError:
                print("Dữ liệu không hợp lệ")

        while True :
            try:
                goal_score = float(input("Điểm ghi bàn :"))

                if goal_score < 0 or goal_score > 10:
                    print("Điểm ghi bàn không hợp lệ!")
                    continue

                break

            except ValueError:
                print("Dữ liệu không hợp lệ")

        player = Player(
            id,
            name,
            speed_score,
            technique_score,
            goal_score
        )

        self.players.append(player)

        print("Thêm cầu thủ thành công!")

    def show_all(self):
        if not self.players:
            print("Danh sách cầu thủ đang rỗng!")
            return

        print("-" * 120)
        print(f"{'Mã cầu thủ':<15}{'Họ tên':<25}{'Tốc độ':<12}{'Kỹ thuật':<12}{'Ghi bàn':<12}{'Phong độ':<15}{'Phân loại'}")
        print("-" * 120)

        for p in self.players:
            print(
                f"{p.id:<15}"
                f"{p.name:<25}"
                f"{p.speed_score:<12}"
                f"{p.technique_score:<12}"
                f"{p.goal_score:<12}"
                f"{p.average_score:<15}"
                f"{p.performance_type}"
            )

    def update_player(self):
        while True:
            update_id = input("Mời bạn nhập vào mã cầu thủ cần cập nhật :")

            if not update_id:
                print("Mã cầu thủ cần cập nhật đang bị trống!")
                continue

            player = self.fino_id(update_id)

            if not player:
                print("Mã cầu thủ không tồn tại!")
                continue

            break

        while True :
            try:
                speed_score = float(input("Điểm tốc độ mới :"))

                if speed_score < 0 or speed_score > 10:
                    print("Điểm tốc độ không hợp lệ!")
                    continue

                break

            except ValueError:
                print("Dữ liệu không hợp lệ")

        while True :
            try:
                technique_score = float(input("Điểm kỹ thuật mới :"))

                if technique_score < 0 or technique_score > 10:
                    print("Điểm kỹ thuật không hợp lệ!")
                    continue

                break

            except ValueError:
                print("Dữ liệu không hợp lệ")

        while True :
            try:
                goal_score = float(input("Điểm ghi bàn mới :"))

                if goal_score < 0 or goal_score > 10:
                    print("Điểm ghi bàn không hợp lệ!")
                    continue

                break

            except ValueError:
                print("Dữ liệu không hợp lệ")

        player.speed_score = speed_score
        player.technique_score = technique_score
        player.goal_score = goal_score

        player.calculate_average()
        player.classify_performance()

        print("Cập nhật cầu thủ thành công!")

    def delete_player(self):
        while True :
            delete_id = input("Mời bạn nhập vào mã cầu thủ muốn xóa :")

            if not delete_id:
                print("Mã cầu thủ không được để trống!")
                continue

            player = self.fino_id(delete_id)

            if not player:
                print("Mã cầu thủ không tồn tại!")
                continue

            break

        self.players.remove(player)

        print("Xóa cầu thủ thành công!")

    def search_player(self):
        keyword = input("Mời bạn nhập tên cầu thủ cần tìm :")

        if not keyword:
            print("Tên tìm kiếm không được để trống!")
            return

        found = False

        print("-" * 120)

        for p in self.players:
            if keyword.lower() in p.name.lower():
                found = True

                print(
                    f"Mã: {p.id} | "
                    f"Tên: {p.name} | "
                    f"Tốc độ: {p.speed_score} | "
                    f"Kỹ thuật: {p.technique_score} | "
                    f"Ghi bàn: {p.goal_score} | "
                    f"Phong độ: {p.average_score} | "
                    f"Loại: {p.performance_type}"
                )

        if not found:
            print("Không tìm thấy cầu thủ!")


def show_menu():
    print("""
================ MENU ================
1. Hiển thị danh sách cầu thủ
2. Thêm cầu thủ mới
3. Cập nhật thông tin cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Thoát
=====================================
""")


def main():
    manager = PlayerManager()

    while True:
        show_menu()

        choice = input("Nhập lựa chọn của bạn : ")

        match choice:
            case "1":
                manager.show_all()

            case "2":
                manager.add_player()

            case "3":
                manager.update_player()

            case "4":
                manager.delete_player()

            case "5":
                manager.search_player()

            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý cầu thủ bóng đá!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()
