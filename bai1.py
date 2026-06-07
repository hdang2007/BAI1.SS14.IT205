# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)

# Cộng thêm 5000 phí đóng gói
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)