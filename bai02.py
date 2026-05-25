""" 
    transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu vì chuỗi trong Python là immutable (bất biến)
    Hàm strip() chỉ tạo ra chuỗi mới chứ không sửa biến cũ nếu không gán lại

    - Chuỗi giao dịch thực tế được phân tách bằng ký tự |
    - transaction.split("-") là sai vì dấu - không phải ký tự phân tách chính của dữ liệu. Dấu - chỉ nằm bên trong mã khóa học PYTHON-01
    - Khi tách sai bằng -, dữ liệu trong parts sẽ bị lệch: ['  nguYEn vAn a | PYTHON', '01 | 15000000 | paid  ']
    - Cần .strip() từng phần sau split() vì sau khi tách bằng |, mỗi dữ liệu vẫn còn khoảng trắng dư ở đầu/cuối
    - Cần chuyển amount từ chuỗi sang số vì dữ liệu lấy từ split() luôn có kiểu string. Nếu muốn tính toán hoặc định dạng tiền thì phải đổi sang int hoặc float

 """

transaction = "   nguyEN vAn a | PYTHON-01 | 15000000 | paid   "

new_trans = transaction.strip()

parts = new_trans.split("|")

student_name = parts[0].title().strip()
course_code = parts[1].upper().strip()
amount = int(parts[2].strip())
status = parts[3].upper().strip()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,}", "VND")
print("Trạng thái:", status)