song = []
while True:
    print("===== MENU QUẢN LÝ DANH SÁCH PHÁT =====")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách ")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")

    choice = input("Mời bạn chọn chức năng (1-5): ")
    if choice == "1":
        while True:
            print("--- Thêm bài hát ---")
            print("1. Chèn vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể")
            print("3. Quay lại")
            total = input("Nhập lựa chọn: ")
            if total == "1":
                song_title = input("Nhập tên bài hát: ")
                song_title = song_title.strip().capitalize()
                song.append(song_title)
                print("Thêm bài hát thành công.")
                print(f"Số lượng bài hát hiện tại trong playlist: {len(song)}")
            elif total == "2":
                song_title = input("Nhập tên bài hát: ")
                song_title = song_title.strip().capitalize()
                position = input("Số thứ tự (index) muốn chèn: ")
                position = position.strip()
                if(position.isdigit()):
                    position = int(position)
                else:
                    print("Vị trí không hợp lệ!")
                    continue
                
                if(position < 0 or position > len(song)):
                    print("Vị trí không hợp lệ.")
                    continue
                song.insert(position , song_title)
                print("Thêm bài hát thành công.")
                print(f"Số lượng bài hát hiện tại trong playlist: {len(song)}")
                
            elif total == "3":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

    elif choice == "2":
        if (len(song) == 0):
            print("Danh sách phát hiện đang trống!")
            continue
        else:
            number = 0
            print("--- DANH SÁCH PHÁT ---")
            for i in song:
                number += 1
                print(f"{number}. {i}")
            print(f"Tổng bài hát: {len(song)}")
    
    elif choice == "3":
        while True:
            print("--- Xóa bài hát ---")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")
            print("3. Quay lại")

            total = input("Nhập lựa chọn: ")
            if total == "1":
                if(len(song) == 0):
                    print("Danh sách phát hiện đang trống!")
                    continue
                else:
                    song_title = input("Nhập tên bài hát cần xóa: ")
                    song_title = song_title.strip().capitalize()
                    if song_title in song:
                        song.remove(song_title)
                        print("Xóa thành công.")
                    else:
                        print("Không tìm thấy bài hát trong danh sách phát.")
            elif total == "2":
                if(len(song) == 0):
                    print("Danh sách phát hiện đang trống!")
                    continue
                position = input("Nhập số thứ tự cần xóa: ")
                position = position.strip()

                if(position.isdigit()):
                    position = int(position)
                    if(position <= 0 or position > len(song)):
                        print("Vị trí không hợp lệ.")
                        continue
                    song.pop(position - 1)
                    print("Xóa thành công.")

                else:
                    print("Vị trí không hợp lệ.")
                    continue

            elif total == "3":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

    elif choice == "4":
        while True:
            print("--- SẮp xếp và trích xuất danh sách ---")
            print("1. Sắp xếp danh sách theo bảng chữ cái A-Z")
            print("2. Hiển thị 3 bái hát đầu tiên")
            print("3. Quay lại")
            total = input("Nhập lựa chọn: ")
            if total == "1":
                if len(song) == 0:
                    print("Danh sách phát đang trống!")
                    continue
                song.sort()
                print("Đã sắp xếp danh sách A-Z.")
                for i in range(len(song)):
                    print(f"{i + 1}. {song[i]}")

            elif total == "2":
                if len(song) == 0:
                    print("Danh sách phát đang trống!")
                    continue
                print("--- 3 bài hát đầu tiên ---")
                first_3 = song[:3]
                for i in range(len(first_3)):
                    print(f"{i + 1}. {first_3[i]}")
            elif total == "3":
                break
            else:
                print("Lựa chọn không hợp lệ!")

    elif choice == "5":
        print("Thoát chương trình.")
        break            
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")