orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False},
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True}
]

def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        total = float(raw_total)

        discount = 0

        if discount_code == 'VIP10':
            discount = total * 0.1
        elif discount_code == 'VIP20':
            discount = total * 0.2

        after_discount = total - discount
        vat = after_discount * 0.1
        final_total = after_discount + vat

        if final_total >= 10000000 and is_vip:
            order_tier = 'HÓA ĐƠN LỚN (VIP)'
        else:
            order_tier = 'HÓA ĐƠN THƯỜNG'

        if discount_code == 'VIP10' or discount_code == 'VIP20':
            discount_text = f'CK ({discount_code}): {discount:,}'
        else:
            discount_text = 'CK: 0'

        print(f'[{order_id}] Tiền hàng: {total} | {discount_text} | VAT 10%: {vat:,} -> Tổng: {final_total:,} VNĐ [{order_tier}]')

    except ValueError:
        print(f"Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")

print('BÁO CÁO XỬ LÝ HÓA ĐƠN AN TOÀN (TRY-EXCEPT & VAT)')
for order in orders:
    safe_process_invoice(order['id'], order['total'], order['discount_code'], order['is_vip'])