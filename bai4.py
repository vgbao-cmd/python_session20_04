import logging
logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)
roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]
def calculate_actual_pay(player):
    if player["status"] == "Benched":
        return player["salary"] * 0.5
    return player["salary"]
def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return
    print("\nĐỘI HÌNH RIKKEI ESPORTS")
    for player in roster_list:
        status = player.get("status", "Unknown")
        name = player["name"]
        if status == "Benched":
            name += " [DỰ BỊ]"
        print(
            f"{player['player_id']} | "
            f"{name} | "
            f"{player['role']} | "
            f"{player['salary']} | "
            f"{status}"
        )
    logging.info("Coach viewed the team roster.")
def sign_player(roster_list):
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    for player in roster_list:
        if player["player_id"] == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(
                f"Failed to sign player - Duplicate player ID {player_id}"
            )
            return
    name = input("Nhập tên tuyển thủ: ").title()
    role = input("Nhập vị trí thi đấu: ").title()
    while True:
        try:
            salary = float(
                input("Nhập mức lương hàng tháng: ")
            )
            if salary <= 0:
                print(
                    "Lương phải là số dương. Vui lòng nhập lại."
                )
                continue
            break
        except ValueError:
            print(
                "Lương phải là số. Vui lòng nhập lại."
            )
            logging.warning(
                "Failed to sign player - Invalid salary input"
            )
    roster_list.append({
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    })
    print(
        f"Thành công: Đã chiêu mộ tuyển thủ {name}."
    )
    logging.info(
        f"Signed new player {name} with salary {salary}"
    )
def update_player_status(roster_list):
    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()
    found_player = None
    for player in roster_list:
        if player["player_id"] == player_id:
            found_player = player
            break
    if found_player is None:
        print(
            f"Không tìm thấy tuyển thủ mang mã {player_id}."
        )
        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )
        return
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái")
    choice = input("Chọn: ")
    if choice == "1":
        old_salary = found_player["salary"]
        while True:
            try:
                new_salary = float(
                    input("Nhập mức lương mới: ")
                )
                if new_salary <= 0:
                    print(
                        "Lương phải là số dương."
                    )
                    continue
                found_player["salary"] = new_salary
                logging.info(
                    f"Updated player {player_id} salary from {old_salary} to {new_salary}"
                )
                print("Cập nhật thành công.")
                break
            except ValueError:
                print(
                    "Lương phải là số."
                )
    elif choice == "2":
        print("1. Active")
        print("2. Benched")
        status_choice = input("Chọn: ")
        if status_choice == "1":
            found_player["status"] = "Active"
        elif status_choice == "2":
            found_player["status"] = "Benched"
        print("Cập nhật thành công.")
        logging.info(
            f"Updated player {player_id} status to {found_player['status']}"
        )
def generate_payroll_report(roster_list):
    if not roster_list:
        print(
            "Đội hình hiện đang trống. Tổng quỹ lương: 0.0"
        )
        return
    total_payroll = 0
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    for player in roster_list:
        try:
            actual_pay = calculate_actual_pay(player)
            print(
                f"{player['player_id']} | "
                f"{player['name']} | "
                f"{player['status']} | "
                f"{player['salary']} | "
                f"{actual_pay}"
            )
            total_payroll += actual_pay
        except KeyError as error:
            print(
                "Lỗi: Một tuyển thủ đang bị thiếu dữ liệu."
            )
            logging.error(
                f"Missing key while generating payroll report: {error}"
            )
    print(
        f"\nTổng quỹ lương hàng tháng: {total_payroll}"
    )
    logging.info(
        f"Generated monthly payroll report. Total: {total_payroll}"
    )
def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                display_roster(roster)
            case "2":
                sign_player(roster)
            case "3":
                update_player_status(roster)
            case "4":
                generate_payroll_report(roster)
            case "5":
                logging.info("System shutdown.")
                print("Thoát hệ thống.")
                break
            case _:
                print("Lựa chọn không hợp lệ.")
if __name__ == "__main__":
    main()