age = int(input("Nhập vào tuổi bệnh nhân : "))
sytolic_blood_pressure = int(input("Nhập vào áp lực máu của bệnh nhân : "))
blood_sugar = int(input("Nhập vào đường huyết của bệnh nhân : "))

if age < 0 or age >75 :
    print("Vui lòng nhập tuổi hợp lệ : ")
if sytolic_blood_pressure >= 140 or sytolic_blood_pressure <= 90 :
    print("Huyết áp tâm thu không hợp lệ . Vui lòng nhập lại :")
if blood_sugar >= 150 :
    print("Đường huyết không hợp lệ . Vui lòng nhập lại : ")

if  age < 75 and 90< sytolic_blood_pressure < 140 and blood_sugar < 150 :
    print (" ĐỦ ĐIỀU KIỆN PHẪU THUẬT ")
else :
    print ("KHÔNG ĐỦ ĐIỀU KIỆN PHẨU THUẬT")
# gộp điều kiện 

if age < 75:
    if sytolic_blood_pressure > 90 and sytolic_blood_pressure < 140:
        if blood_sugar < 150:
            print(" ĐỦ ĐIỀU KIỆN PHẪU THUẬT ")
        else:
            print("KHÔNG ĐỦ ĐIỀU KIỆN PHẨU THUẬT")
    else :
        print("KHÔNG ĐỦ ĐIỀU KIỆN PHẨU THUẬT")
else :
    print("KHÔNG ĐỦ ĐIỀU KIỆN PHẨU THUẬT")
# if lồng nhau 