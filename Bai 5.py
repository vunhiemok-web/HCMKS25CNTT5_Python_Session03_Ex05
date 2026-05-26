

#  TÊN BIẾN           | CÂU HỎI INPUT                           | KIỂU DỮ LIỆU | VALIDATION                       

#  employee_id        | Enter Employee ID                       | str          | Không được rỗng                  
#  employee_name      | Enter Full Name                         | str          | Không được rỗng                  
#  current_salary     | Enter Current Salary in VND             | float        | > 0                              
#  performance_score  | Enter Performance Score (1.0 -> 5.0)   | float         | 1.0 <= score <= 5.0              
#  experience_years   | Enter Year of Experience                | int          | >= 0                             

# Bắt đầu chương trình
# In lời chào
# while chương trình còn chạy:

#     Nhập employee_id
#         nếu rỗng -> nhập lại

#     Nhập employee_name
#         nếu rỗng -> nhập lại

#     Nhập current_salary
#         nếu <= 0 -> nhập lại

#     Nhập performance_score
#         nếu ngoài khoảng 1.0 -> 5.0 -> nhập lại

#     Nhập experience_years
#         nếu < 0 -> nhập lại

#     In hồ sơ điện tử

#     In system log bằng type()

#     Hỏi tiếp tục?
#         nếu n -> kết thúc

# Kết thúc chương trình

print("=" * 60)
print("        TECHCORP - HR SELF SERVICE KIOSK")
print("=" * 60)

# Vòng lặp ngoài cho phép nhập nhiều nhân viên
while True:

    print("\n[Nhập thông tin nhân viên]\n")

    while True:

        employee_id = input(
            "1. Enter Employee ID (Example: DEV01): "
        )

        if employee_id.strip() == "":
            print("[!] LỖI: Employee ID không được để trống!")
        else:
            break

    while True:

        employee_name = input(
            "2. Enter Full Name (Example: Nguyen Van A): "
        )

        if employee_name.strip() == "":
            print("[!] LỖI: Họ tên không được để trống!")
        else:
            break

    while True:

        current_salary = float(
            input(
                "3. Enter Current Salary in VND (Number > 0): "
            )
        )

        if current_salary <= 0:
            print(
                "[!] LỖI: Lương không thể là số âm hoặc bằng 0. "
                "Vui lòng nhập lại!"
            )
        else:
            break

    while True:

        performance_score = float(
            input(
                "4. Enter Performance Score (1.0 to 5.0): "
            )
        )

        if performance_score < 1.0 or performance_score > 5.0:

            print(
                "[!] LỖI: Điểm KPI phải nằm trong khoảng "
                "từ 1.0 đến 5.0!"
            )

        else:
            break

    while True:

        experience_years = int(
            input(
                "5. Enter Year of Experience (Integer >= 0): "
            )
        )

        if experience_years < 0:
            print(
                "[!] LỖI: Số năm kinh nghiệm không được âm!"
            )
        else:
            break

    print("\n" + "=" * 55)
    print("               E-PROFILE CẬP NHẬT")
    print("=" * 55)

    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {current_salary:,.0f} VND")
    print(f"- KPI Score: {performance_score} / 5.0")
    print(f"- Experience: {experience_years} years")

    print("\n" + "=" * 55)
    print("                  IT SYSTEM LOG")
    print("=" * 55)

    print(f"employee_id         | {type(employee_id)}")
    print(f"employee_name       | {type(employee_name)}")
    print(f"current_salary      | {type(current_salary)}")
    print(f"performance_score   | {type(performance_score)}")
    print(f"experience_years    | {type(experience_years)}")

    continue_choice = input(
        "\nDo you want to enter another employee? (y/n): "
    )

    if continue_choice.lower() == "n":
        print("\nĐang tắt Kiosk... Tạm biệt!")
        break