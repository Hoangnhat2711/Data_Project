#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
➕ INSERT MISSING TEST IMAGES
================================================================================
Script để bổ sung các ảnh thiếu vào Test_ImageCaptioning.csv
Tương tự như insert_missing_images.py nhưng cho test dataset

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os

def insert_missing_test_images(csv_path, missing_image_data):
    """
    Bổ sung các dòng thiếu vào Test_ImageCaptioning.csv
    
    Args:
        csv_path (str): Đường dẫn đến file CSV
        missing_image_data (list): Danh sách tuple (line_number, image_filename)
    """
    print("➕ INSERT MISSING TEST IMAGES")
    print("=" * 80)
    print(f"📄 CSV file: {csv_path}")
    print(f"🔢 Missing images: {len(missing_image_data)}")
    print("=" * 80)
    
    # Kiểm tra file có tồn tại không
    if not os.path.exists(csv_path):
        print(f"❌ File không tồn tại: {csv_path}")
        return False
    
    # Tạo backup
    backup_path = csv_path.replace(".csv", "_backup.csv")
    if os.path.exists(csv_path):
        os.rename(csv_path, backup_path)
        print(f"💾 Tạo backup: {backup_path}")
    
    # Đọc file backup
    print("📖 Đang đọc file backup...")
    try:
        df = pd.read_csv(backup_path)
        print(f"✅ Đọc thành công: {len(df)} rows")
    except Exception as e:
        print(f"❌ Lỗi đọc file: {e}")
        return False
    
    # Tạo DataFrame cho các dòng thiếu
    print(f"\n🔧 Tạo {len(missing_image_data)} dòng thiếu...")
    new_rows = []
    
    for line_num, img_name in missing_image_data:
        # Tạo dòng mới với tất cả cột = None, chỉ điền line_number và image_filename
        new_row = {col: None for col in df.columns}
        new_row['line_number'] = line_num
        new_row['image_filename'] = img_name
        new_rows.append(new_row)
        print(f"   Line {line_num}: {img_name}")
    
    # Tạo DataFrame mới
    new_df = pd.DataFrame(new_rows)
    print(f"✅ Tạo thành công {len(new_df)} dòng mới")
    
    # Merge với DataFrame gốc
    print(f"\n🔗 Đang merge DataFrame...")
    try:
        combined_df = pd.concat([df, new_df], ignore_index=True)
        print(f"✅ Merge thành công: {len(combined_df)} rows")
    except Exception as e:
        print(f"❌ Lỗi merge: {e}")
        return False
    
    # Sắp xếp theo line_number
    print(f"🔄 Đang sắp xếp theo line_number...")
    try:
        combined_df = combined_df.sort_values(by='line_number').reset_index(drop=True)
        print(f"✅ Sắp xếp thành công")
    except Exception as e:
        print(f"❌ Lỗi sắp xếp: {e}")
        return False
    
    # Lưu file mới
    print(f"\n💾 Đang lưu file mới...")
    try:
        combined_df.to_csv(csv_path, index=False)
        print(f"✅ Lưu thành công: {csv_path}")
    except Exception as e:
        print(f"❌ Lỗi lưu file: {e}")
        return False
    
    # Thống kê cuối cùng
    print(f"\n📊 THỐNG KÊ CUỐI CÙNG")
    print("=" * 80)
    print(f"📄 File gốc: {os.path.basename(backup_path)}")
    print(f"📄 File mới: {os.path.basename(csv_path)}")
    print(f"📊 Rows gốc: {len(df)}")
    print(f"📊 Rows mới: {len(combined_df)}")
    print(f"📊 Đã thêm: {len(missing_image_data)} rows")
    
    # Kiểm tra line_number range
    if 'line_number' in combined_df.columns:
        min_line = combined_df['line_number'].min()
        max_line = combined_df['line_number'].max()
        unique_lines = combined_df['line_number'].nunique()
        print(f"🔢 Line number range: {min_line} - {max_line}")
        print(f"🔢 Unique line numbers: {unique_lines}")
    
    # Kiểm tra image_filename
    if 'image_filename' in combined_df.columns:
        unique_images = combined_df['image_filename'].nunique()
        print(f"🖼️  Unique images: {unique_images}")
    
    # Kiểm tra dòng trống
    empty_rows = combined_df['line_number'].isna().sum()
    print(f"📊 Empty rows: {empty_rows}")
    
    print("=" * 80)
    print("✅ HOÀN THÀNH BỔ SUNG TEST IMAGES!")
    print("=" * 80)
    
    return True

def main():
    """Hàm chính"""
    # Dữ liệu ảnh thiếu (từ kết quả find_missing_test_image_names.py)
    missing_test_image_data = [
        (258, 'testD03_20250813180208_007.jpg'),
        (260, 'testD03_20250813180208_009.jpg'),
        (267, 'testD03_20250813180208_016.jpg'),
        (273, 'testD03_20250813180208_022.jpg'),
        (277, 'testD03_20250813180208_026.jpg'),
        (356, 'testD03_20250813194049_005.jpg'),
        (499, 'testD03_20250813211925_048.jpg'),
        (668, 'testD04_20250813214438_017.jpg'),
        (1617, 'testD13_20250813130916_039.jpg'),
    ]
    
    # Đường dẫn file CSV
    csv_file = "/Users/tranhoangnhat/Desktop/untitled folder/Dehues5K/Test_ImageCaptioning.csv"
    
    print("➕ BỔ SUNG ẢNH THIẾU - TEST DATASET")
    print("=" * 80)
    print(f"📄 CSV file: {csv_file}")
    print(f"🔢 Missing images: {len(missing_test_image_data)}")
    print("=" * 80)
    
    # Thực hiện bổ sung
    success = insert_missing_test_images(csv_file, missing_test_image_data)
    
    if success:
        print("\n🎉 BỔ SUNG TEST IMAGES THÀNH CÔNG!")
        print("💡 Test dataset giờ đã đủ 1727 ảnh")
    else:
        print("\n❌ BỔ SUNG TEST IMAGES THẤT BẠI!")

if __name__ == "__main__":
    main()
