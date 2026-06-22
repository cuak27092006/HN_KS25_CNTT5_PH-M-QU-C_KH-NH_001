class Player :
    def __int__(self, id ,name ,speed_score ,technique_score ,goal_score ):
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
        average_score = self.speed_score * 0.03 + self.technique_score * 0.04 + self.goal_score *0.03
        self.average_score = average_score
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
        pass
    def add_player(self):
        while True :
            id = input("Mời bạn nhập vào mã cầu thủ :")
            if not id :
                print("Mã cầu thủ không được để trống!")
            if self.fino_id(id):
                print("Mã cầu thủ đã tồn tại!")
            break
        while True :
            name = input("Mời bạn nhập vào tên cầu thủ :")
            if not name :
                print("Tên không được để trống !")
            break
        while True :
            try:
                speed_score = int(input("Điểm tốc độ :"))
                if speed_score < 0 or speed_score > 10:
                    print("Điểm tốc độ không hợp lệ!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        while True :
            try:
                technique_score  = int(input("Điểm kỹ thuật :"))
                if technique_score < 0 or technique_score > 10:
                    print("Điểm kỹ thuật không hợp lệ!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        while True :
            try:
                goal_score = int(input("Điểm ghi bàn :"))
                if goal_score < 0 or goal_score > 10:
                    print("Điểm ghi bàn không hợp lệ!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        
        print("Thêm cầu thủ thành công!")     
    def show_all(self):
        if not self.players:
            print("Danh sách cầu thủ đang rỗng!")
        print("________________________________________________________________________________________________")
        print(f"|{'Mã cầu thủ'}|{'Họ tên'}|{'Tốc độ'}|{'Kỹ thuật'}|{'Ghi bàn'}|{'Điểm phong độ'}|{'Phân loại'}|")
        print("________________________________________________________________________________________________")
        for p in self.players:
            print(f"|{p.id}|{p.name}|{p.speed_score}|{p.technique_score }|{p.goal_score}|{p.average_score}|{p.performance_type }|")

    def update_player(self):
        while True:
            update_id = input("Mơi bạn nhập vào mã cầu thủ cần cập nhật :")
            if not update_id:
                print("Mã cầu thủ cần cập nhật đang bị trống!")
                continue
            if not self.fino_id(update_id):
                print("Mã cầu thủ không tồn tại")
                continue
            break
        while True :
            try:
                speed_score = int(input("Điểm tốc độ mới :"))
                if speed_score < 0 or speed_score > 10:
                    print("Điểm tốc độ không hợp lệ!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        while True :
            try:
                technique_score  = int(input("Điểm kỹ thuật mới :"))
                if technique_score < 0 or technique_score > 10:
                    print("Điểm kỹ thuật không hợp lệ!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        while True :
            try:
                goal_score = int(input("Điểm ghi bàn mới :"))
                if goal_score < 0 or goal_score > 10:
                    print("Điểm ghi bàn không hợp lệ!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ")
        



            
        
    def delete_player(self):
        pass
    def search_player(self):
        pass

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
    manager = PlayerManager
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn:")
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
                print("lựa chọn không hợp lệ!")
main()









