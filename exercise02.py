# Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?: do hàm .strip() chỉ tạo ra một chuỗi mới đã cắt khoảng trắng, chứ ko làm thay đổi giá trị của biến transactino 
# Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?: Chuỗi giao dịch thực tế được phân tách bằng ký tự dấu gach đứng |
# Vì sao transaction.split("-") là sai?: do hàm .split() khi không truyền tham só mặc định sẽ tách chuôi theo khoảng trắng, khi đó chuỗi dữ liêj gốc lại dùng dấu | để phân tách các trường thông tin dẫn đến việc tách bị sai hoàn toàn cấu trúc
# Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?: do tách theo khoảng trắng, kết quả là parts[0] chỉ lấy được cữ ngUyen thay vì toàn bộ họ tên, còn dấu | cũng bị biến thành một phần tử riêng biệt trong danh sách, làm lệnh toàn bộ chỉ số ở các bước sau
# Vì sao cần .strip() lại từng phần sau khi split()?: dùng split('|'), các khoảng trắng nằm sát dấu | vẫn bị dính vào các đầu chuỗi con, do đó cần .strip() từng phần để làm sạch hoaonf toàn khoảng trắng ở hai đầu mỗi trường dữ liệu
# Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền? : vì dữ liệu cắt ra từ chuỗi ban đầu luôn có kiểu chuỗi string. Python không hỗ trợ định dạng phân tách hàng nghìn như dấu phẩy trên kiểu chuỗii, bắt buộc phải ép kiểu nó sang số nguyên int() hoặc float() thì mới áp dụng được các cú pháp định dạng tiền tệ.

#sửa lại code:
transaction = " nguYen vAn a | PYT010-01 | 15000000 | paid "

parts = transaction.strip().split("|")

raw_name = parts[0].strip()
student_code = parts[1].strip().upper()
raw_amount = parts[2].strip()
status = parts[3].strip().upper()

words = raw_name.split()
student_name = " ".join([word.capitalize() for word in words])

amount = int(raw_amount)

print("Học viên:", student_name)
print("Khóc học:", student_code)
print(f"Số tiền: {amount:,} VND")
print("Trạng thái:", status)