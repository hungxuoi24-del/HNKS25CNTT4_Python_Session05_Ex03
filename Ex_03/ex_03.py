while True:
    room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))
    if room_count <= 0:
        print("Số lượng phòng học không hợp lệ! Nhập lại")
    else:
        break

for room in range(1, room_count + 1):
    print(f"\nPhòng học {room}:")

    while True:
        row_count = int(input("Nhập số hàng ghế của phòng: "))
        seat_count = int(input(f"Nhập số ghế trên mỗi hàng: "))
        
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng học này")
            continue
        elif row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
        else:
            break
    
    print("\n--- SƠ ĐỒ LỚP HỌC ---")
    for row in range(row_count):
        for seat in range(seat_count):
            print("*", end = "")
        print()