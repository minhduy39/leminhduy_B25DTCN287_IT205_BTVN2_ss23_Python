
"""
Module: disk_manager.py
Trách nhiệm: Quản lý và tính toán tối ưu hóa không gian lưu trữ vật lý trên ổ đĩa.
"""
import math

def calculate_disk_blocks(size_bytes: int, block_size: int = 4096) -> int:
    """
    Tính toán chính xác số lượng khối ổ đĩa (Blocks) chiếm dụng thực tế.
    Áp dụng thuật toán làm tròn lên (Ceiling Division) để phản ánh cơ chế lưu trữ
    của các phân vùng định dạng hệ thống (mặc định block size của NTFS/EXT4 là 4KB).

    Args:
        size_bytes (int): Dung lượng thực tế của tệp tin tính bằng Bytes.
        block_size (int): Kích thước một khối phân vùng ổ đĩa (mặc định 4096 Bytes = 4KB).

    Returns:
        int: Số lượng khối (Blocks) mà tệp tin sẽ chiếm dụng trên ổ đĩa vật lý.
    """
    if size_bytes <= 0:
        return 0
    
    return math.ceil(size_bytes / block_size)