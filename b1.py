total_bill = 0

total_first = int(input('Nhập tổng tiền hóa đơn ban đầu: '))

print('--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---')
if (total_first >= 500000):
    discount = total_first * 0.1

    total_bill = total_first - discount

print(f'Số tiền được giảm giá: {discount} VND')
print(f'Tổng tiền khách phải trả: {total_bill} VND')