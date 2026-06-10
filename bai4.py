import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

ACTIVE = "Active"
BENCHED = "Benched"

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": ACTIVE
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": ACTIVE
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": BENCHED
    }
]


def calculate_actual_pay(player):
    """
    Tính lương thực nhận.
    """

    salary = player["salary"]

    if player["status"] == BENCHED:
        return salary * 0.5

    return salary


def display_roster(roster_list):
    """
    Hiển thị đội hình.
    """

    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")

    for player in roster_list:

        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"

        name = player["name"]

        if status == BENCHED:
            name += " [DỰ BỊ]"

        print(
            f"{player['player_id']:8} | "
            f"{name:20} | "
            f"{player['role']:12} | "
            f"{player['salary']:10,.1f} | "
            f"{status}"
        )

    logging.info("Coach viewed the team roster.")


def sign_player(roster_list):
    """
    Chiêu mộ tuyển thủ mới.
    """

    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    for player in roster_list:
        if player["player_id"] == player_id:
            print("Mã tuyển thủ đã tồn tại.")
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
                print("Lương phải là số dương.")
                continue

            break

        except ValueError:
            print("Lương phải là số.")
            logging.warning(
                "Failed to sign player - Invalid salary input"
            )

    roster_list.append(
        {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": ACTIVE
        }
    )

    logging.info(
        f"Signed new player {name} with salary {salary}"
    )

    print("Chiêu mộ thành công.")


def update_player_status(roster_list):
    """
    Cập nhật lương hoặc trạng thái.
    """

    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()

    player_found = None

    for player in roster_list:
        if player["player_id"] == player_id:
            player_found = player
            break

    if not player_found:
        print("Không tìm thấy tuyển thủ.")

        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )
        return

    print("\n1. Cập nhật lương")
    print("2. Cập nhật trạng thái")

    choice = input("Chọn: ")

    if choice == "1":

        old_salary = player_found["salary"]

        while True:

            try:

                new_salary = float(
                    input("Nhập lương mới: ")
                )

                if new_salary <= 0:
                    print("Lương phải lớn hơn 0.")
                    continue

                player_found["salary"] = new_salary

                logging.info(
                    f"Updated player {player_id} salary "
                    f"from {old_salary} to {new_salary}"
                )

                print("Cập nhật thành công.")
                break

            except ValueError:
                print("Lương phải là số.")

    elif choice == "2":

        print("1. Active")
        print("2. Benched")

        status_choice = input("Chọn trạng thái: ")

        old_status = player_found["status"]

        if status_choice == "1":
            player_found["status"] = ACTIVE
        elif status_choice == "2":
            player_found["status"] = BENCHED

        logging.info(
            f"Updated player {player_id} status "
            f"from {old_status} to {player_found['status']}"
        )

        print("Cập nhật thành công.")


def generate_payroll_report(roster_list):
    """
    Báo cáo quỹ lương.
    """

    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    total = 0

    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")

    try:

        for player in roster_list:

            actual_pay = calculate_actual_pay(player)

            total += actual_pay

            print(
                f"{player['player_id']:8} | "
                f"{player['name']:10} | "
                f"{player['status']:8} | "
                f"{player['salary']:10,.1f} | "
                f"{actual_pay:10,.1f}"
            )

    except KeyError as error:

        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")

        logging.error(
            f"Missing key while generating payroll report: {error}"
        )

        return

    print("-" * 70)
    print(f"Tổng quỹ lương hàng tháng: {total}")

    logging.info(
        f"Generated monthly payroll report. Total: {total}"
    )


def main():

    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH =====")
        print("1. Xem đội hình")
        print("2. Chiêu mộ tuyển thủ")
        print("3. Cập nhật thông tin")
        print("4. Báo cáo quỹ lương")
        print("5. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            display_roster(roster)

        elif choice == "2":
            sign_player(roster)

        elif choice == "3":
            update_player_status(roster)

        elif choice == "4":
            generate_payroll_report(roster)

        elif choice == "5":
            logging.info("System shutdown.")
            print("Tạm biệt.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()