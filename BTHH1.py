cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
check = 0 
sl = 0 
while check != 5 : 
    print(
"""
=============================================
SHOPEE CART MANAGEMENT SYSTEM
1. Xem chi tiết giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
Mời bạn chọn chức năng (1-5):
=============================================
"""
    )
    check = input("Nhập lựa chọn của bạn : ")
    match check : 
        case "1" : 
            print("--- CHI TIẾT GIỎ HÀNG ---")
            a = 0 
            b = 0 
            print(f"{'STT':<4} | {'Mã SP':<6} | {'Tên Sản Phẩm':<20} | {'SL':<4} | {'Đơn giá':<10} | {'Thành Tiền':<7} ")
            print("="*75)
            for i , j in enumerate(cart_items, start = 1) : 
                ma, tensp , so_luong,dgia = j 
                thanhtien = so_luong*dgia
                a += so_luong
                b += thanhtien
                print(f"{i:<4} | {ma:<6} | {tensp:<20} | {so_luong:<4} | {dgia:<10} | {thanhtien:<7} ")
            print("="*75)
            print(f"=> TỔNG SỐ SẢN PHẨM TRONG GIỎ HÀNG : {a}")
            print(f"=> TỔNG TIỀN THANH TOÁN : {b:,}đ")
        case "2" : 
            a = (input("Nhập mã sản phẩm : ")).strip().upper()
            for i in cart_items :  
                if a in i  : 
                    them = int(input("Nhập số lượng sản phẩm : "))
                    i[2] = i[2] + them
                    break
            else :
                print("=== Mã sản phẩm không tồn tại trong giỏ hàng. ===\n")
                tensp = input("Nhập tên sản phẩm : ").strip().upper()
                sl = 0 
                while sl <= 0 :
                    sl = int(input("Nhập số lượng sản phẩm : "))
                    if sl <= 0 : 
                        print("Số lượng không hợp lệ ")
                dgia = -1
                while dgia < 0  :
                    dgia = int(input("Nhập đơn giá san phẩm : "))
                    if dgia < 0 :
                        print("Đơn giá không hợp lệ , vui lòng nhập lại ")
                thanhtien = sl*dgia
                cart_items.append([a,tensp,sl,dgia ])
                print("Thêm đơn hàng thành công !")
        case "3" : 
            print("\n=== Cập nhật số lượng ===\n")
            ma = input("Nhập mã sản phẩm : ").strip().upper()
            sl = int(input("Nhập số lượng sản phẩm : "))
            for i in cart_items : 
                if ma in i : 
                    i[2] = sl
                    break
            else : 
                print("Không tìm thấy mã sản phẩm trong danh sách")
        case "4" : 
            print("\n=== XÓA SẢN PHẨM ===\n")
            ma = input("Nhập mã sản phẩm : ").strip().upper()
            for i in range(len(cart_items)) : 
                if ma == cart_items[i] : 
                    xoa = cart_items.pop(cart_items[i])
                    print(f"Đã xóa thành sản phẩm mã : {ma}")
                    print(xoa)
                    break
            else : 
                print("Không tìm thấy mã sản phẩm trong danh sách")
        case "5" :
            print("Thoát chương trình : ")
            break 
        case _:
            print("Lựa chọn không hợp lệ ! Vui lòng nhập lại ")






