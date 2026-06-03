# Phân tích và thiết kế giải pháp
# Input
# Lựa chọn menu (str)
# Mã sản phẩm (str)
# Số lượng mua (int)
# Số lượng nhập kho (int)
# Output
# Danh sách sản phẩm và trạng thái tồn kho
# Thông báo bán hàng/nhập kho
# Báo cáo doanh thu
# Thông báo lỗi khi dữ liệu không hợp lệ
# Giải pháp
# Dùng list chứa các dictionary
# Chuẩn hóa mã sản phẩm:
# product_id = product_id.strip().upper()
# Tìm sản phẩm bằng vòng lặp
# Kiểm tra số lượng:
# quantity > 0
# Bán hàng:
# quantity -= sold_quantity
# sold += sold_quantity
# Doanh thu:
# revenue = price * sold
# Tìm sản phẩm bán chạy nhất:
# max(product_list, key=lambda x: x["sold"])
# Pseudocode
# Lặp vô hạn:
# Hiển thị menu
# Nhập lựa chọn
# 1. Hiển thị sản phẩm
# 2. Bán sản phẩm
# 3. Nhập kho
# 4. Báo cáo doanh thu
# 5. Thoát
# Nếu sai menu:
# Thông báo lỗi

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5},
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3},
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7}
]

while True:
    print("""
===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình
""")
    choice = input("Nhập lựa chọn: ").strip()
    match choice:
        case "1":
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Trạng thái: {status}")
        case "2":
            product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
            if found_product is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue
            try:
                buy_quantity = int(input("Nhập số lượng khách mua: "))
                if buy_quantity <= 0:
                    print("Số lượng mua không hợp lệ")
                    continue
            except ValueError:
                print("Số lượng mua không hợp lệ")
                continue
            if buy_quantity > found_product["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue
            found_product["quantity"] -= buy_quantity
            found_product["sold"] += buy_quantity
            total_money = buy_quantity * found_product["price"]
            print(f"Khách cần thanh toán: {total_money}")
        case "3":
            product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
            if found_product is None:
                print("Không tìm thấy sản phẩm cần nhập kho")
                continue
            try:
                import_quantity = int(input("Nhập số lượng nhập thêm: "))
                if import_quantity <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                    continue
            except ValueError:
                print("Số lượng nhập kho không hợp lệ")
                continue
            found_product["quantity"] += import_quantity
            print("Nhập kho thành công")
        case "4":
            total_revenue = 0
            total_sold = 0
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for index, product in enumerate(product_list, start=1):
                revenue = product["price"] * product["sold"]
                total_revenue += revenue
                total_sold += product["sold"]
                print(f"{index}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {revenue}")
            if total_sold == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                best_seller = max(product_list,key=lambda item: item["sold"])
                print(f"\nTổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: "f"{best_seller['product_name']}")
        case "5":
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")