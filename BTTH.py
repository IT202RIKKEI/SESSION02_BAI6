# Thu thập dữ liệu đầu vào 
patient_name = input("1. Nhập họ và tên bệnh nhân : ")
patient_DOB = int(input("2. Nhập năm sinh bệnh nhân      : "))
sick_days = int(input("3. nhập số ngày bị bệnh  : "))
body_temperature = float(input("4. nhập số nhiệt độ cơ thể  : "))
service_fee = float(input("5. nhập vào chi phí khám bệnh  : "))

is_valid = True
# validate dữ liệu

if not patient_name.strip():
    print("tên không được để trống")
    is_valid = False
elif patient_DOB < 1900 or patient_DOB > 2026:
    print("năm không hợp lệ")
    is_valid = False
elif sick_days < 0:
    print("số ngày k được bé hơn 0")
    is_valid = False
elif body_temperature < 30 or body_temperature > 45:
    print("nhiệt độ không hợp lệ")
    is_valid = False
elif service_fee < 0:
    print("phí điều trị không hợp lệ")
    is_valid = False

# 3. Tính toán thông tin
# tính tuổi bệnh nhân
if is_valid:
    current_age = 2026 - patient_DOB
    surcharge = service_fee * 0.1
    total_fee = service_fee + surcharge

    # 4. Phân loại tình trạng sức khỏe
    if body_temperature > 38 and sick_days > 3:
        current_status = "Nguy hiểm"
    elif body_temperature > 38:
        current_status = "Sốt cao"
    elif body_temperature > 37.5:
        current_status = "Sốt nhẹ"
    else:
        current_status = "Bình thường"

    # 5. Đánh giá mức độ ưu tiên (Nested If)
    if current_status.lower() == "nguy hiểm":
        if current_age > 60:
            priority_status = "Cấp cứu"
        else:
            priority_status = "Ưu tiên cao"
    else:
        priority_status = "Bình thường"
    

    # 6. Đánh giá mức chi phí (Toán tử 3 ngôi)
    # toán tử 3 ngôi
    fee_level = "Cao" if total_fee > 500000 else "Thấp"

    # đầu ra
    print("---Kết quả---")
    print("Tên: ", patient_name)
    print("Tuổi: ", current_age)
    print("Nhiệt độ: ", body_temperature)
    print("Số ngày bệnh: ", sick_days)
    print("Tình trạng: ", current_status)
    print("Mức độ ưu tiên: ", priority_status)
    print(f"Tổng chi phí: {total_fee} VND")
    print("Mức chi phí: ", fee_level)
else:
    print("\n[HỆ THỐNG TỪ CHỐI] Dữ liệu đầu vào bị lỗi. Vui lòng nhập lại!")