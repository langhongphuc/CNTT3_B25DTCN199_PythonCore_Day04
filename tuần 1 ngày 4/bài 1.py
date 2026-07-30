raw_registers = [
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"}
]

def validate_registration_input(name, email, phone):
    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_phone = phone.strip()

    if '@' not in clean_email:
        return clean_name, clean_email, clean_phone, False, 'Thiếu @'

    if len(clean_phone) != 10:
        return clean_name, clean_email, clean_phone, False, 'SĐT phải có 10 chữ số'

    if not phone.isdigit():
        return clean_name, clean_email, clean_phone, False, 'SĐT không được chứa chữ'

    if not phone.startswith(('03', '05', '07', '08', '09')):
        return clean_name, clean_email, clean_phone, False, 'Sai đầu số VN'

    return clean_name, clean_email, clean_phone, True, ''

print('BÁO CÁO CHUẨN HÓA & VALIDATE THÔNG TIN ĐĂNG KÝ')
for i in range(len(raw_registers)):
    student = raw_registers[i]

    name, email, phone, valid, message = validate_registration_input(student['name'], student['email'], student['phone'])

    if valid:
        status = 'HỢP LỆ'
    else:
        status = f'KHÔNG HỢP LỆ ({message})'

    print(f'[{i + 1}] {name} | Email: {email} | SĐT: {phone} -> Trạng thái: {status}')