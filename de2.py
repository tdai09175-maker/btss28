class Product:
    def __init__(self,id,name,import_price,quantity,storage_fee):
        self.id = id
        self.name = name
        self.import_price = import_price
        self.quantity = quantity
        self.storage_fee = storage_fee
        self.total_value=0
        self.stock_status=''

    def calculate_total_value(self):
        self.total_value = (self.import_price*self.quantity)+self.storage_fee
    
    def classify_stock_status(self):
        if self.total_value >= 30000000:
            self.stock_status ='Rất cao (Rủi ro ứ đọng vốn)'
        elif self.total_value >= 15000000 and self.total_value < 30000000:
            self.stock_status ='Cao (Cần chú ý)'
        elif self.total_value >= 9000000 and self.total_value < 15000000:
            self.stock_status ='Trung bình'
        else:
            self.stock_status ='Thấp (An toàn)'

class ProductManager :
    def __init__(self):
        self.products=[]
    
    def add_product(self):
        id_product = input('Bạn hãy nhập id :').strip().upper()
        if id_product == '':
            print('Mã sản phẩm không được để trống')
            return
        flag=False
        for i in range(0,len(self.products)):
            if id_product == self.products[i].id:
                flag=True
                print('Mã id đã bị trùng')
                return
            
        name_product = input('Hãy nhập tên sản phẩm:').strip().title()
        if name_product =='':
            print('Không được để trống tên')
            return
        try:
            import_price_product = int(input('Bạn hãy nhập giá nhập:'))
            if import_price_product < 0:
                print('Không được nhập số âm')
                return
            if import_price_product == '':
                print('Không được bỏ trống')
                return
        except ValueError:
            print('Không được nhập chữ')
            return
        

        try:
            storage_fee_product = int(input('Bạn hãy nhập chi phí kho:'))
            if storage_fee_product < 0:
                print('Không được nhập số âm')
                return
            if storage_fee_product == '':
                print('Không được bỏ trống')
                return
        except ValueError:
            print('Không được nhập chữ')
            return
        
        try:
            quantity_product = int(input('Bạn hãy nhập số lượng sản phẩm:'))
            if quantity_product < 0:
                print('Không được nhập số âm')
                return
            if quantity_product == '':
                print('Không được bỏ trống')
                return
            if not quantity_product >=0 and quantity_product <1000:
                print('Quá số lượng cho phép')
                return
        except ValueError:
            print('Không được nhập chữ')
            return
        
        new_product = Product(id_product,name_product,import_price_product,quantity_product,storage_fee_product)
        new_product.calculate_total_value()
        new_product.classify_stock_status()
        self.products.append(new_product)
        print('Thêm thành công')

    def show_product(self):
        if len(self.products) == 0:
            print('Danh sách trống')
            return
        else:
            print('===Danh sách sản phẩm===')
            for i in range(0,len(self.products)):
                print(f'Mã sản phẩm: {self.products[i].id} | Tên sản phẩm: {self.products[i].name} | Giá nhập :{self.products[i].import_price} | Số lượng: {self.products[i].quantity} | Chi phí kho: {self.products[i].storage_fee} |Tổng giá trị: {self.products[i].total_value} | Trạng thái {self.products[i].stock_status}')
    
    def update_product(self):
        update_id = input('Bạn hãy nhập vào id cần cập nhập:').strip().upper()
        flag=False
        for i in range(0,len(self.products)):
            if update_id == self.products[i].id:
                flag=True
                try:
                    update_import_price = int(input('Bạn hãy cập nhập giá nhập:'))
                    if update_import_price < 0:
                        print('Không được nhập số âm')
                        return
                    if update_import_price == '':
                        print('Không được bỏ trống')
                        return
                except ValueError:
                    print('Không được nhập chữ')
                    return
                
                try:
                    update_quantity = int(input('Bạn hãy cập nhập số lượng:'))
                    if update_quantity < 0:
                        print('Không được nhập số âm')
                        return
                    if update_quantity== '':
                        print('Không được bỏ trống')
                        return
                    
                    if not update_quantity >=0 and update_quantity <1000:
                        print('Quá số lượng cho phép')
                        return
                except ValueError:
                    print('Không được nhập chữ')
                    return
                
                try:
                    update_storage_fee = int(input('Bạn hãy cập nhập chi phí kho:'))
                    if update_storage_fee < 0:
                        print('Không được nhập số âm')
                        return
                    if update_storage_fee == '':
                        print('Không được bỏ trống')
                        return
                except ValueError:
                    print('Không được nhập chữ')
                    return
                
                self.products[i].import_price = update_import_price
                self.products[i].quantity = update_quantity
                self.products[i].storage_fee = update_storage_fee
                self.products[i].calculate_total_value()
                self.products[i]. classify_stock_status()
                print('Cập nhập thành công')
        
        if not flag:
            print('Không tìm thấy')
    
    def delete_product(self):
        delete_id = input('Hãy nhập id cần xóa:').strip().upper()
        if delete_id=='':
            print('Không được bỏ trống')
            return
        else:
            flag=False
            for i in range(0,len(self.products)):
                if delete_id == self.products[i].id:
                    flag=True
                    confirm = input('Bạn có chắc muốn xóa( y/n):').strip().lower()
                    if confirm =='y':
                        self.products.pop(i)
                        print('Xóa thành công')
                    else:
                        print('Sản phẩm sẽ được giữ lại')

            if not flag:
                print('Không tìm thấy')
    
    def search_product(self):
        name_search= input('Bạn hãy nhập tên cần xóa:').strip().title()
        flag=False
        print('===Sản phẩm bạn tìm===')
        for i in range(0,len(self.products)):
            if name_search in self.products[i].name:
                flag=True
                print(f'Mã sản phẩm: {self.products[i].id} | Tên sản phẩm: {self.products[i].name} | Giá nhập :{self.products[i].import_price} | Số lượng: {self.products[i].quantity} | Chi phí kho: {self.products[i].storage_fee} |Tổng giá trị: {self.products[i].total_value} | Trạng thái {self.products[i].stock_status}')

        if not flag:
            print('Tìm không thấy')
    

                
                


manager= ProductManager()
def menu():
    while True:
        print("""================ MENU ================
1. Hiển thị danh sách sản phẩm trong kho
2. Nhập sản phẩm mới vào kho
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm khỏi kho
5. Tìm kiếm sản phẩm theo tên
6. Thoát
=====================================
""")
        choice = input('Hãy nhập lựa chọn của bạn:')
        match choice:
            case '1':
                manager.show_product()
            case '2':
                manager.add_product()
            case '3':
                manager.update_product()
            case '4':
                manager.delete_product()
            case '5':
                manager.search_product()
            case '6':
                print('Chương trình kết thúc.')
                break
            case _:
                print('Lỗi nhập liệu')
            

menu()
        


        

        
        