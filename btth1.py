username = ""
video_title = ""
video_description = ""
hashtags = []

while True:

    print("\n===== HỆ THỐNG KIỂM DUYỆT VIDEO TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
        continue

    if choice == 1:

        username = input("Nhập tên tài khoản: ")
        video_title = input("Nhập tiêu đề video: ")
        video_description = input("Nhập mô tả video: ")
        hashtag_input = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        if video_description.strip() == "":
            print("Mô tả video không được rỗng")
            continue

        clean_username = username.strip()

        clean_title = video_title.strip().title()

        clean_description = video_description.strip()

        hashtag_list = hashtag_input.split(",")

        hashtags = []

        for tag in hashtag_list:

            tag = tag.strip()

            if tag != "":
                hashtags.append(tag)

        description_length = len(clean_description)

        word_count = len(clean_description.split())

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print("Tên tài khoản:", clean_username)

        print("Tiêu đề video:", clean_title)

        print("Mô tả video:", clean_description)

        print("Độ dài mô tả:", description_length)

        print("Số lượng từ:", word_count)

        print("Danh sách hashtag:", hashtags)

        print("Số lượng hashtag:", len(hashtags))

        print("Mô tả chữ thường:")
        print(clean_description.lower())

        print("Mô tả chữ hoa:")
        print(clean_description.upper())

    elif choice == 2:

        input_username = input("Nhập tên tài khoản: ")

        if input_username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        normalized_name = input_username.strip().lower()

        if not normalized_name.startswith("@"):
            normalized_name = "@" + normalized_name

        print("Tên tài khoản ban đầu:", input_username)

        print("Tên tài khoản sau chuẩn hóa:", normalized_name)

    elif choice == 3:

        new_hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

        if new_hashtag == "":
            print("Hashtag không được rỗng")

        elif not new_hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")

        elif len(new_hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")

        elif " " in new_hashtag:
            print("Hashtag không được chứa khoảng trắng")

        else:

            is_valid = True

            for char in new_hashtag[1:]:

                if not (char.isalnum() or char == "_"):
                    is_valid = False
                    break

            if is_valid:

                print("Hashtag hợp lệ")

                hashtags.append(new_hashtag)

                print("Đã thêm hashtag vào danh sách hiện tại.")

                print("Danh sách hashtag:", hashtags)

            else:
                print("Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới")

    elif choice == 4:

        if video_description.strip() == "":
            print("Chưa có mô tả video để xử lý.")
            continue

        old_keyword = input("Nhập từ khóa cần tìm: ").strip()

        new_keyword = input("Nhập từ khóa thay thế: ").strip()

        if old_keyword in video_description:

            count = video_description.count(old_keyword)

            updated_description = video_description.replace(
                old_keyword,
                new_keyword
            )

            print("Mô tả sau khi thay thế:")
            print(updated_description)

            print("Số lần xuất hiện:", count)

            video_description = updated_description

        else:
            print("Không tìm thấy từ khóa trong mô tả video.")

    elif choice == 5:

        print("Thoát chương trình")

        break