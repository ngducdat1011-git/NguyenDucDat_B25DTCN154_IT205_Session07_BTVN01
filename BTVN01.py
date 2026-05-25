student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  student01@gmail.com  "

new_student_name = student_name.strip().title()
new_student_code = student_code.strip().upper()
new_email = email.strip().lower()

print(new_student_name)
print(new_student_code)
print(new_email)

""" 
Phân tích:
- student_name.strip() không làm thay đổi biến student_name vì khi dùng strip() kết quả của biến mới được tạo mới và lưu vào một chỗ khác
- vì student_name.title() chỉ tạo ra một chuỗi mới nhưng chưa gán lại kết quả
- vì student_code.upper() chỉ tạo ra một chuỗi mới nhưng chưa gán lại kết quả
- Muốn các phương thức xử lý chuỗi có hiệu lực thì ta phải gán lại giá trị cho biến

"""