# Phân tích
"""
Hiện tại không lỗi mà là điền sai dữ liệu khi in
nghiên nhân:
tên beenhk nhân thì phải là dữ liệu name_patient
tuổi = age
symptom triệu chứng 
phải điển dúng với in put

"""

# Sửa lỗi
name_patient = input("Nhap ten benh nhan: ")
age = int(input("Nhap tuoi: "))
symptom = input("Nhap benh: ")

print("-- PHIEU KHAM BENH ---")

print("Ten benh nhan: " + name_patient)
print("Tuoi: "+ str(age))
print("Trieu chung: " + symptom)

