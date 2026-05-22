qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print('--------- MENU ---------')
    print('1. Xem báo cáo tồn kho')
    print('2. Nhập kho')
    print('3. Xuất kho')
    print('4. Cảnh báo hàng tồn kho thấp')
    print('0. Thoát chương trình')

    choice = int(input('Nhập lựa chọn: '))

    if choice == 1:
        print(f'Số lượng Laptop là {qty_laptop}')
        print('*' * qty_laptop)
 
        print(f'Số lượng điện thoại là {qty_phone}')
        print('*' * qty_phone)

        print(f'Số lượng máy tính bảng là {qty_tablet}')
        print('*' * qty_tablet)

    elif choice == 2:
        while True:
            print('Bạn muốn nhập hàng nào ? 1-Laptop, 2-Phone, 3-Tablet')
            choose = input('Nhập lựa chọn của bạn: ')

            if choose == '1':
                add_lap = int(input('Số lượng bạn muốn nhập là: '))

                if add_lap >= 0:
                    qty_laptop += add_lap
                    print('Nhập kho thành công')
                    break
                else:
                    print('Số lượng không hợp lệ')
                    continue

            if choose == '2':
                add_phone = int(input('Số lượng bạn muốn nhập là: '))

                if add_phone >= 0:
                    qty_phone += add_phone
                    print('Nhập kho thành công')
                    break
                else:
                    print('Số lượng không hợp lệ')
                    continue

            if choose == '3':
                add_tablet = int(input('Số lượng bạn muốn nhập là: '))

                if add_tablet >= 0:
                    qty_tablet += add_tablet
                    print('Nhập kho thành công')
                    break
                else:
                    print('Số lượng không hợp lệ')
                    continue

    
    elif choice == 3:
        while True:
            print('Bạn muốn xuất hàng nào ? 1-Laptop, 2-Phone, 3-Tablet')
            choose = input('Nhập lựa chọn của bạn: ')

            if choose == '1':
                less_lap = int(input('Số lượng bạn muốn xuất là: '))

                if less_lap > qty_laptop:
                    print('Số lượng mặt hàng không đủ')
                    break
                elif 0 <= less_lap <= qty_laptop:
                    qty_laptop -= less_lap
                    print('Xuất hàng thành công')
                    break
                else:
                    print('Số lượng không hợp lệ')
                    break
                
            if choose == '2':
                less_phone = int(input('Số lượng bạn muốn xuất là: '))

                if less_phone > qty_phone:
                    print('Số lượng mặt hàng không đủ')
                    break
                elif 0 <= less_phone <= qty_phone:
                    qty_phone -= less_phone
                    print('Xuất hàng thành công')
                    break
                else:
                    print('Số lượng không hợp lệ')
                    break

            if choose == '3':
                less_tablet = int(input('Số lượng bạn muốn xuất là: '))

                if less_tablet > qty_tablet:
                    print('Số lượng mặt hàng không đủ')
                    break
                elif 0 <= less_tablet <= qty_tablet:
                    qty_tablet -= less_tablet
                    print('Xuất hàng thành công')
                    break
                else:
                    print('Số lượng không hợp lệ')
                    break

    elif choice == 4:
        if qty_laptop < 10:
            print(f'[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm)')

        if qty_phone < 10:
            print(f'[CẢNH BÁO] Mặt hàng điện thoại sắp hết (Chỉ còn {qty_phone} sản phẩm)')

        if qty_tablet < 10:
            print(f'[CẢNH BÁO] Mặt hàng máy tính bảng sắp hết (Chỉ còn {qty_tablet} sản phẩm)')

    elif choice == 0:
        print('Đã thoát chương trình')
        break

    else:
        print('Lựa chọn không hợp lệ')
        continue