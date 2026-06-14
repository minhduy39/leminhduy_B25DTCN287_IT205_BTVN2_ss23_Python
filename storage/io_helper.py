"""
Module: io_helper.py
Trách nhiệm: Tương tác an toàn với hệ điều hành thông qua thư viện os, tránh lỗi tranh chấp tài nguyên.
"""
import os

def safe_create_dir(path: str) -> bool:
    """
    Khởi tạo thư mục lưu trữ một cách an toàn trên hệ thống.
    Sử dụng os.makedirs với tham số chống đè trùng lặp dữ liệu để tránh sập luồng xử lý.

    Args:
        path (str): Đường dẫn thư mục cần khởi tạo (ví dụ: 'media_vault/video').

    Returns:
        bool: True nếu tạo mới thành công hoặc thư mục đã tồn tại từ trước; False nếu xảy ra lỗi hệ thống nghiêm trọng.
    """
    try:

        os.makedirs(path, exist_ok=True)
        return True
    except OSError as error:
        print(f"[SYSTEM ERROR] Không thể khởi tạo thư mục vật lý tại '{path}': {error}")
        return False