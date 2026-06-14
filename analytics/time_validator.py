
"""
Module: time_validator.py
Trách nhiệm: Phân tích, chuẩn hóa và kiểm tra chất lượng dữ liệu thời gian của tệp tin đầu vào.
"""
from datetime import datetime

def parse_and_inspect_date(date_str: str) -> datetime:
    """
    Giải mã chuỗi ngày tháng từ biên tập viên gửi về và kiểm tra tính hợp lệ.
    Bẫy các lỗi định dạng ngày sai quy chuẩn thực tế (ví dụ: ngày 31 tháng 6) 
    bằng cơ chế try-except nhằm bảo vệ luồng dữ liệu liên tục của hệ thống.

    Args:
        date_str (str): Chuỗi ngày tháng đầu vào từ phòng hậu kỳ (Định dạng kỳ vọng: YYYY-MM-DD).

    Returns:
        datetime: Đối tượng datetime đại diện cho ngày upload hợp lệ.

    Raises:
        ValueError: Trả về lỗi chi tiết nếu ngày không tồn tại hoặc sai định dạng chuỗi.
    """
    if not isinstance(date_str, str):
        raise ValueError(f"Dữ liệu đầu vào phải là chuỗi ký tự, nhận được kiểu {type(date_str).__name__}")
        
    try:
        valid_date = datetime.strptime(date_str.strip(), "%Y-%m-%d")
        return valid_date
    except ValueError as parse_error:
        raise ValueError(f"Định dạng ngày upload '{date_str}' không tồn tại") from parse_error