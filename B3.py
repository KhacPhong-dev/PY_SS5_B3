room_count = int(input("Nhập số lượng phòng học: "))

if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
    exit()

for i in range(room_count):
    print(f"\nPhòng {i + 1}")

    rows = int(input("Nhập số hàng ghế: "))
    cols = int(input("Nhập số ghế mỗi hàng: "))

    if rows > 10 or cols > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        break

    if rows <= 0 or cols <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue

    for _ in range(rows):
        print("*" * cols)
        
# nhập số phòng
# nếu <=0: dừng

# lặp phòng:
#     nhập rows, cols
#     nếu >10: dừng
#     nếu <=0: bỏ qua
#     in rows x cols "*"