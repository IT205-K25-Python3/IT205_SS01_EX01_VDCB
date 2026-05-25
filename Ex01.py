"""
lệnh print cuối dùng sai tên biến 


không crash do Python không kiểm tra ngữ nghĩa của biến chỉ cần biến tồn tại và kiểu dữ liệu hợp lệ là chương trình chạy bình thường. 
print('Tên bệnh nhân:', symptom)    # name_patient
print('Tuổi:', name_patient)        # age
print('Triệu chứng:', age)          # symptom
"""


print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ')

name_patient = input('Nhập tên bệnh nhân: ')
age          = int(input('Nhập tuổi: '))
symptom      = input('Mời bạn nhập triệu chứng bệnh: ')

print(' --- PHIẾU KHÁM BỆNH --- ')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:',          age)            
print('Triệu chứng:',   symptom)     