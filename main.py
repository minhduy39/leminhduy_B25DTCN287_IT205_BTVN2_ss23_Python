"""
Module: main.py
Trách nhiệm: Nhận dữ liệu thô, điều phối xử lý qua các module của hệ thống, và xuất báo cáo trạng thái lưu trữ trực quan.
"""

from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

DISK_BLOCK_SIZE_BYTES = 4096  
BASE_VAULT_DIR = "media_vault"  

raw_files = [
    {
        "filename": "pod_ep1.mp3", 
        "size_bytes": 4500, 
        "duration_sec": 180, 
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4", 
        "size_bytes": 105000, 
        "duration_sec": 145, 
        "upload_at": "2026-06-31" 
    },
    {
        "filename": "clip_short.mp4", 
        "size_bytes": 8200, 
        "duration_sec": 15, 
        "upload_at": "2026-05-15"
    }
]

def main():
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... ", end="")
    
    if safe_create_dir(BASE_VAULT_DIR):
        print("Hoàn tất.")
    else:
        print("THẤT BẠI. Dừng tiến trình hệ thống.")
        return

    print("-" * 75)
    
    total_processed_files = len(raw_files)
    successful_count = 0

    for file_info in raw_files:
        file_name = file_info["filename"]
        size_bytes = file_info["size_bytes"]
        upload_date_raw = file_info["upload_at"]
        
        print(f"[TỆP TIN: {file_name}]")
        
        try:
            parse_and_inspect_date(upload_date_raw)
            
            allocated_blocks = calculate_disk_blocks(size_bytes, DISK_BLOCK_SIZE_BYTES)
            
            file_extension = file_name.split(".")[-1].lower()
            category_dir = "audio" if file_extension in ["mp3", "wav", "aac"] else "video"
            
            target_path = f"{BASE_VAULT_DIR}/{category_dir}"
            safe_create_dir(target_path)
            
            print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
            print(f" + Số khối phân vùng (4KB Block): {allocated_blocks} Blocks")
            print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{category_dir}')")
            
            successful_count += 1
            
        except ValueError as exception_message:
            print(f" + Trạng thái phân loại: THẤT BẠI (Lỗi: {exception_message})")
            
        print()

    print("=" * 56)
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {successful_count}/{total_processed_files} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    main()