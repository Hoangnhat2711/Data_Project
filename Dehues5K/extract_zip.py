#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script giải nén file zip Dehues.zip
Output: Giải nén vào thư mục Dehues5K
"""

import os
import zipfile
import shutil
from pathlib import Path

# Thử import tqdm để hiển thị progress bar
try:
    from tqdm import tqdm
    HAS_TQDM = True
except ImportError:
    HAS_TQDM = False
    print("⚠️  Gợi ý: Cài đặt tqdm để có progress bar đẹp hơn: pip install tqdm")

def extract_zip(zip_path, output_dir, folder_name):
    """
    Giải nén file zip vào thư mục cụ thể
    
    Args:
        zip_path: Đường dẫn đến file zip
        output_dir: Thư mục chứa kết quả giải nén
        folder_name: Tên thư mục sẽ được tạo ra
    """
    print("=" * 60)
    print("🗜️  ZIP EXTRACTION SCRIPT")
    print("=" * 60)
    
    # Kiểm tra file zip có tồn tại không
    if not os.path.exists(zip_path):
        print(f"❌ File zip không tồn tại: {zip_path}")
        return False
    
    print(f"📁 File zip: {zip_path}")
    print(f"📊 Kích thước file: {os.path.getsize(zip_path) / (1024*1024):.2f} MB")
    
    # Tạo đường dẫn thư mục output
    extract_folder = os.path.join(output_dir, folder_name)
    
    print(f"📂 Thư mục output: {extract_folder}")
    
    # Kiểm tra thư mục output có tồn tại không
    if os.path.exists(extract_folder):
        print(f"⚠️  Thư mục {extract_folder} đã tồn tại!")
        response = input("Bạn có muốn xóa và giải nén lại? (y/n): ")
        if response.lower() == 'y':
            print(f"🗑️  Đang xóa thư mục cũ...")
            shutil.rmtree(extract_folder)
        else:
            print("❌ Hủy giải nén")
            return False
    
    # Tạo thư mục output nếu chưa tồn tại
    os.makedirs(extract_folder, exist_ok=True)
    
    print(f"\n" + "-" * 60)
    
    try:
        # Mở file zip
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            # Lấy danh sách files trong zip
            file_list = zip_ref.namelist()
            total_files = len(file_list)
            
            print(f"📋 Tổng số files trong zip: {total_files}")
            print(f"🚀 Bắt đầu giải nén...\n")
            
            # Giải nén với progress bar
            if HAS_TQDM:
                # Sử dụng tqdm progress bar
                extracted_count = 0
                for file_name in tqdm(file_list, desc="📦 Giải nén", unit=" file", ncols=80):
                    zip_ref.extract(file_name, extract_folder)
                    extracted_count += 1
                
                print(f"\n✅ Đã giải nén thành công {extracted_count} files")
            else:
                # Fallback: hiển thị tiến độ đơn giản
                extracted_count = 0
                for i, file_name in enumerate(file_list, 1):
                    zip_ref.extract(file_name, extract_folder)
                    extracted_count += 1
                    
                    # Hiển thị tiến độ mỗi 100 files hoặc mỗi 10% tiến độ
                    if i % max(1, total_files // 10) == 0 or i == total_files:
                        progress = (i / total_files) * 100
                        bar_length = 40
                        filled = int(bar_length * i / total_files)
                        bar = '█' * filled + '░' * (bar_length - filled)
                        print(f"📊 [{bar}] {i}/{total_files} ({progress:.1f}%)")
                
                print(f"✅ Đã giải nén thành công {extracted_count} files")
            
        # Thống kê kết quả
        print("\n" + "-" * 60)
        print("📊 THỐNG KÊ KẾT QUẢ")
        print("-" * 60)
        
        # Đếm files và folders sau khi giải nén
        total_items = 0
        total_files_result = 0
        total_dirs_result = 0
        
        for root, dirs, files in os.walk(extract_folder):
            total_files_result += len(files)
            total_dirs_result += len(dirs)
            total_items += len(files) + len(dirs)
        
        print(f"📁 Tổng số thư mục: {total_dirs_result}")
        print(f"📄 Tổng số files: {total_files_result}")
        print(f"📊 Tổng số items: {total_items}")
        
        # Tính kích thước thư mục
        total_size = 0
        for root, dirs, files in os.walk(extract_folder):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    total_size += os.path.getsize(file_path)
                except:
                    pass
        
        print(f"💾 Kích thước sau giải nén: {total_size / (1024*1024):.2f} MB")
        
        print("\n" + "=" * 60)
        print(f"🎉 GIẢI NÉN HOÀN TẤT!")
        print(f"📂 Kết quả lưu tại: {extract_folder}")
        print("=" * 60)
        
        return True
        
    except zipfile.BadZipFile:
        print(f"❌ File zip bị lỗi hoặc không phải file zip hợp lệ")
        return False
    except Exception as e:
        print(f"❌ Lỗi khi giải nén: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Hàm main"""
    # Đường dẫn file zip
    zip_path = "/content/drive/MyDrive/Deheus-Data/Dehues.zip"
    
    # Thư mục output
    output_dir = "/content/drive/MyDrive/Deheus-Data"
    
    # Tên thư mục sẽ được tạo
    folder_name = "Dehues5K"
    
    # Chạy giải nén
    success = extract_zip(zip_path, output_dir, folder_name)
    
    if success:
        print("\n✅ Script hoàn thành thành công!")
    else:
        print("\n❌ Script gặp lỗi!")

if __name__ == "__main__":
    main()

