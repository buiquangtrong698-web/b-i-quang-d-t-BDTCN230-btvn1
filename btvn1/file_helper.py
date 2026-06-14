import os


def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)

    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")