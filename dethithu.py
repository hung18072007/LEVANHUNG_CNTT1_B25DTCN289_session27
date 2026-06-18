class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = (self.price * self.quantity_sold) - self.discount
        if revenue < 0:
            self.total_revenue = 0
        else: 
            self.total_revenue = revenue   

    def classify_revenue(self):
        if self.total_revenue >= 50000000:
            self.revenue_type = "Cao"
        elif self.total_revenue >= 20000000:
            self.revenue_type = "Khá"
        elif self.total_revenue >= 5000000:
            self.revenue_type = "Trung bình"
        else:
            self.revenue_type = "Thấp"

class ProductManager:
    def __init__(self):
        self.products = []

    def show_all(self):
        if len(self.products) == 0:
            print("\nDanh sách sản phẩm đang rỗng!")
            return
            
        print("\n--- DANH SÁCH SẢN PHẨM ---")
        for item in self.products:
            print(f"ID: {item.id} | NAME: {item.name} | PRICE: {item.price} | QUANTITY: {item.quantity_sold} | DISCOUNT: {item.discount} | TOTAL_REVENUE: {item.total_revenue} | REVENUE_TYPE: {item.revenue_type}")
            
    def add_product(self):
        try:
            product_id = input("Mời bạn nhập mã sản phẩm: ").strip()
            if product_id == "":
                print("Mã sản phẩm không được rỗng")
                return

            for p in self.products:
                if p.id.upper() == product_id.upper():
                    print("Mã sản phẩm đã tồn tại!")
                    return

            name_product = input("Mời bạn nhập tên sản phẩm cần thêm: ").strip()
            if name_product == "":
                print("Tên sản phẩm không được rỗng")
                return

            price_product = float(input("Mời bạn nhập giá bán của sản phẩm: "))
            if price_product < 0:
                print("Giá bán phải lớn hơn hoặc bằng 0")
                return

            quantity_product = int(input("Mời bạn nhập số lượng bán ra: "))
            if quantity_product < 0 or quantity_product > 10000:
                print("Số lượng bán không hợp lệ (phải từ 0 đến 10,000)")
                return

            discount_product = float(input("Mời bạn nhập số tiền giảm giá: "))
            if discount_product < 0:
                print("Giảm giá phải lớn hơn hoặc bằng 0")
                return
                
            new_product = Product(product_id, name_product, price_product, quantity_product, discount_product)
            self.products.append(new_product)
            print("Thêm sản phẩm thành công!")

        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập đúng định dạng số.")

    def update_product(self):
        print("\n--- CẬP NHẬT SẢN PHẨM ---")
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        found = False
        
        for p in self.products:
            if p.id.upper() == product_id.upper():
                found = True
                try:
                    new_price = float(input("Nhập giá bán mới của sản phẩm: "))
                    if new_price < 0: 
                        print("Dữ liệu không hợp lệ (Giá phải >= 0)!")
                        return
                        
                    new_quantity = int(input("Mời bạn nhập số lượng bán ra mới: "))
                    if new_quantity < 0 or new_quantity > 10000:
                        print("Dữ liệu mới không hợp lệ (SL từ 0 -> 10,000)!")
                        return
                        
                    new_discount = float(input("Mời bạn nhập số tiền giảm giá mới: "))
                    if new_discount < 0:
                        print("Dữ liệu không hợp lệ (Giảm giá phải >= 0)!")
                        return
                    
                    p.price = new_price
                    p.quantity_sold = new_quantity
                    p.discount = new_discount
                    
                    p.calculate_revenue()
                    p.classify_revenue()
                    print("Cập nhật sản phẩm thành công!")
                    return
                except ValueError:
                    print("Dữ liệu nhập vào phải là số!")
                    return
                    
        if not found:
            print("Không tìm thấy sản phẩm cần cập nhật!")

    def delete_product(self):
        print("\n--- XÓA SẢN PHẨM ---")
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip()
        
        for p in self.products:
            if p.id.upper() == product_id.upper():
                confirm = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip().upper()
                if confirm == 'Y':
                    self.products.remove(p)
                    print("Xóa sản phẩm thành công!")
                elif confirm == 'N':
                    print("Đã hủy thao tác xóa!")
                else:
                    print("Lựa chọn không hợp lệ!")
                return
        print("Không tìm thấy sản phẩm cần xóa!")

    def search_product(self):
        print("\n--- TÌM KIẾM SẢN PHẨM ---")
        keyword = input("Nhập từ khóa tìm kiếm (tên sản phẩm): ").strip().upper()
        found = False
        
        for p in self.products:
            if keyword in p.name.upper():
                print(f"ID: {p.id} | NAME: {p.name} | PRICE: {p.price} | QUANTITY: {p.quantity_sold} | TOTAL_REVENUE: {p.total_revenue} | TYPE: {p.revenue_type}")
                found = True
                
        if not found:
            print("Không tìm thấy sản phẩm phù hợp!")

    def statistics(self):
        if len(self.products) == 0:
            print("\nChưa có dữ liệu để thống kê!")
            return
            
        thap = 0
        trung_binh = 0
        kha = 0
        cao = 0
        for p in self.products:

            if p.total_revenue >= 50000000:
                cao += 1
            elif p.total_revenue >= 20000000:
                kha += 1
            elif p.total_revenue >= 5000000:
                trung_binh += 1
            else:
                thap += 1
                
        print("\n--- THỐNG KÊ SỐ LƯỢNG SẢN PHẨM THEO NHÓM DOANH THU ---")
        print(f"Thấp: {thap}")
        print(f"Trung bình: {trung_binh}")
        print(f"Khá: {kha}")
        print(f"Cao: {cao}")

manager = ProductManager()

manager.products.append(Product("SP001", "Laptop Dell", 15000000, 3, 2000000))
manager.products.append(Product("SP002", "Chuột Logitech", 350000, 20, 500000))

while True:
    print("""
    ================ MENU ================
    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm mới
    3. Cập nhật sản phẩm
    4. Xóa sản phẩm
    5. Tìm kiếm sản phẩm
    6. Thống kê doanh thu
    7. Thoát
    =====================================""")
    
    choose = input("Nhập lựa chọn của bạn: ").strip()
    
    match choose:
        case "1":
            manager.show_all()
        case "2":
            manager.add_product()
        case "3":
            manager.update_product()
        case "4":
            manager.delete_product()
        case "5":
            manager.search_product()
        case "6":
            manager.statistics()
        case "7":
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 7!")