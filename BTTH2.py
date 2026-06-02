playlist = []

while True:
    print("=" * 60)
    print("      PLAYLIST MANAGEMENT SYSTEM")
    print("=" * 60)
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")
    print("=" * 60)

    choice = input("Mời bạn chọn chức năng (1-5): ")

    match choice:

        case "1":

            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí bất kỳ")

            sub_choice = input("Lựa chọn: ")
            song_name = input("Nhập tên bài hát: ")

            if sub_choice == "1":

                playlist.append(song_name)

                print("Thêm bài hát thành công!")
                print("Số lượng bài hát hiện tại:", len(playlist))

            elif sub_choice == "2":

                index = input("Nhập vị trí muốn chèn: ")

                if not index.isdigit():
                    print("Vị trí không hợp lệ.")
                else:
                    index = int(index)

                    if index > len(playlist):
                        print("Vị trí không hợp lệ.")
                    else:
                        playlist.insert(index, song_name)

                        print("Thêm bài hát thành công!")
                        print("Số lượng bài hát hiện tại:", len(playlist))

            else:
                print("Lựa chọn không hợp lệ")

        case "2":

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:

                print("===== DANH SÁCH PHÁT =====")

                for i in range(len(playlist)):
                    print(f"{i + 1}. {playlist[i]}")

        case "3":

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")

            else:

                print("1. Xóa theo tên")
                print("2. Xóa theo vị trí")

                sub_choice = input("Lựa chọn: ")

                if sub_choice == "1":

                    song_name = input("Nhập tên bài hát cần xóa: ")

                    if song_name in playlist:

                        playlist.remove(song_name)

                        print(f"Đã xóa bài hát {song_name}")

                    else:
                        print("Không tìm thấy bài hát trong danh sách phát.")

                elif sub_choice == "2":

                    index = input("Nhập vị trí muốn xóa: ")

                    if not index.isdigit():
                        print("Vị trí không hợp lệ.")

                    else:

                        index = int(index)

                        if index < 1 or index > len(playlist):
                            print("Vị trí không hợp lệ.")

                        else:

                            deleted_song = playlist.pop(index - 1)

                            print(f"Đã xóa bài hát {deleted_song}")

        case "4":

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")

            else:

                print("1. Sắp xếp A-Z")
                print("2. Hiển thị 3 bài hát đầu tiên")

                sub_choice = input("Lựa chọn: ")

                if sub_choice == "1":

                    playlist.sort()

                    print("Danh sách sau khi sắp xếp:")

                    for i in range(len(playlist)):
                        print(f"{i + 1}. {playlist[i]}")

                elif sub_choice == "2":

                    print("3 bài hát đầu tiên:")

                    for i in range(min(3, len(playlist))):
                        print(playlist[i])

                else:
                    print("Lựa chọn không hợp lệ")

        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")