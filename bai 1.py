# phần Lỗi do người lập trình dù đã đúng theo code nhưnng
# Bị sai do Đặt Dữ liệu sai khi in ra dẫn đến sự sai dữ liệu
# Nguyên nhân: Người làm không xác định đúng dữ liệu để làm đầu ra

# Sửa lỗi


print("-- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---")
name_patient = input("Nhập tên bệnh nhân: ")
age =  int(input("Mời bạn nhập tuổi: "))
symptom = input("Mời bạn nhập triệu chứng bệnh: ")

print ("--- PHIẾU KHÁM BỆNH --- ")
print("Tên bệnh nhân:",name_patient )
print("Tuổi:", age)
print("Triệu chứng:", symptom)

