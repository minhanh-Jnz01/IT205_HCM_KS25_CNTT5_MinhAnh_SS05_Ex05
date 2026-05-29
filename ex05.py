# Input:
# - Lựa chọn menu (int)
# - Số lượng chi nhánh (int)
# - Số lớp học mỗi chi nhánh (int)
# - Số học viên từng lớp (int)

# Output:
# - Tổng số học viên từng chi nhánh
# - Danh sách lớp dưới 10 học viên
# - Chi nhánh có nhiều học viên nhất
# - Thông báo lỗi nếu nhập sai

# Giải pháp:
# - Dùng while True tạo menu
# - Dùng match-case xử lý chức năng
# - Dùng nested loop:
#   + Loop ngoài duyệt chi nhánh
#   + Loop trong duyệt lớp học
# - Kiểm tra dữ liệu:
#   + Menu sai -> nhập lại
#   + Học viên âm -> báo lỗi, bỏ qua

# Thuật toán:
# 1. Hiển thị menu
# 2. Nhập lựa chọn
# 3. Nếu chọn 1:
#    - Nhập dữ liệu
#    - Thống kê học viên
#    - Tìm chi nhánh lớn nhất
# 4. Nếu chọn 2:
#    - Hiển thị hướng dẫn
# 5. Nếu chọn 3:
#    - Thoát chương trình

while True:
    print("====MENU====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    print("-->> Mời bạn nhập lựa chọn: ")

    choice = input("Lựa chọn: ")

    if choice != "1" and choice != "2" and choice != "3":
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    match choice:
        case 1: 
            branch_count = int(input("Nhập số lượng chi nhánh: "))
            if branch_count <= 0:
                print("Số lượng chi nhánh phải lớn hơn 0!")
                continue
            class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))
            if class_count <= 0:
                print("Số lớp học phải lớn hơn 0!")
                continue

            max_students = -1
            best_branch = 0

            for branch in range(1, branch_count + 1):
                print(f"Chi nhánh {branch}")

                total_students = 0
                low_class = ""

                for classroom in range(1, class_count + 1):
                    student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
                    if student_count < 0:
                        print("Số học viên không hợp lệ!")
                        continue
                    total_students += student_count

                    if student_count < 10:
                        low_class += f"Lớp {classroom}: {student_count} học viên "

                print(f"Chi nhánh {branch}: {total_students} học viên ")

                if low_class == "":
                    print("Không có lớp nào dưới 10 học viên")
                else:
                    print("Danh sách lớp dưới 10 học viên:")
                    print(low_class)

                if total_students > max_students:
                    max_students = total_students
                    best_branch = branch

            if best_branch != 0:
                print(
                    f"Chi nhánh có tổng số học viên cao nhất: "
                    f"Chi nhánh {best_branch} "
                    f"({max_students} học viên)"
                )
        case 2:

            print("===== HƯỚNG DẪN SỬ DỤNG =====")
            print("- Nhập số lượng chi nhánh")
            print("- Nhập số lớp của mỗi chi nhánh")
            print("- Nhập số học viên từng lớp")
            print("- Hệ thống sẽ thống kê tổng học viên")
            print("- Hiển thị lớp dưới 10 học viên")
            print("- Tìm chi nhánh có nhiều học viên nhất")

        case 3:

            print("Thoát chương trình")
            break