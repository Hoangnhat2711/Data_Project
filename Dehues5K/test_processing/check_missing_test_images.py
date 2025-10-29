#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔍 CHECK MISSING TEST IMAGES
================================================================================
Script để kiểm tra xem Test_ImageCaptioning.csv có đủ 1727 ảnh không
Tương tự như check_missing_images.py nhưng cho test dataset

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os

def check_missing_test_images(csv_path, expected_start, expected_end):
    """
    Kiểm tra xem CSV có đủ tất cả line_number từ expected_start đến expected_end không
    
    Args:
        csv_path (str): Đường dẫn đến file CSV
        expected_start (int): Line number bắt đầu mong đợi
        expected_end (int): Line number kết thúc mong đợi
    
    Returns:
        list: Danh sách các line_number bị thiếu
    """
    print("🔍 CHECK MISSING TEST IMAGES")
    print("=" * 80)
    print(f"📄 CSV file: {csv_path}")
    print(f"🔢 Expected range: {expected_start} - {expected_end}")
    print("=" * 80)
    
    # Kiểm tra file có tồn tại không
    if not os.path.exists(csv_path):
        print(f"❌ File không tồn tại: {csv_path}")
        return []
    
    # Đọc CSV
    print("📖 Đang đọc CSV file...")
    try:
        df = pd.read_csv(csv_path)
        print(f"✅ Đọc thành công: {len(df)} rows")
    except Exception as e:
        print(f"❌ Lỗi đọc CSV: {e}")
        return []
    
    # Kiểm tra cột line_number
    if 'line_number' not in df.columns:
        print("❌ Không tìm thấy cột 'line_number'")
        print(f"📋 Các cột có sẵn: {list(df.columns)}")
        return []
    
    # Lấy tất cả line_number có trong CSV
    present_lines = set(df['line_number'].dropna().astype(int))
    print(f"📊 Số line_number có trong CSV: {len(present_lines)}")
    
    # Tạo set tất cả line_number mong đợi
    all_expected_lines = set(range(expected_start, expected_end + 1))
    print(f"📊 Số line_number mong đợi: {len(all_expected_lines)}")
    
    # Tìm các line_number bị thiếu
    missing_lines = sorted(list(all_expected_lines - present_lines))
    
    # Hiển thị kết quả
    print("\n📊 KẾT QUẢ KIỂM TRA")
    print("=" * 80)
    
    if not missing_lines:
        print("✅ HOÀN HẢO! Không thiếu line_number nào")
        print(f"📊 Có đủ {len(present_lines)} line_number từ {expected_start} đến {expected_end}")
    else:
        print(f"⚠️  PHÁT HIỆN THIẾU: {len(missing_lines)} line_number")
        print(f"📊 Có trong file: {len(present_lines)} line_number")
        print(f"📊 Mong đợi: {len(all_expected_lines)} line_number")
        print(f"📊 Thiếu: {len(missing_lines)} line_number")
        
        print(f"\n📋 DANH SÁCH LINE_NUMBER BỊ THIẾU:")
        print("-" * 50)
        
        # Hiển thị theo nhóm 10
        for i in range(0, len(missing_lines), 10):
            group = missing_lines[i:i+10]
            print(f"   {', '.join(map(str, group))}")
        
        print("-" * 50)
        print(f"📊 Tổng cộng: {len(missing_lines)} line_number bị thiếu")
    
    # Thống kê bổ sung
    print(f"\n📈 THỐNG KÊ BỔ SUNG")
    print("=" * 80)
    print(f"📄 File: {os.path.basename(csv_path)}")
    print(f"📊 Tổng rows: {len(df)}")
    print(f"📊 Unique line_number: {len(present_lines)}")
    print(f"📊 Expected range: {expected_start} - {expected_end}")
    print(f"📊 Coverage: {len(present_lines)}/{len(all_expected_lines)} ({len(present_lines)/len(all_expected_lines)*100:.2f}%)")
    
    if 'image_filename' in df.columns:
        unique_images = df['image_filename'].nunique()
        print(f"🖼️  Unique images: {unique_images}")
    
    print("=" * 80)
    print("✅ HOÀN THÀNH KIỂM TRA!")
    print("=" * 80)
    
    return missing_lines

def main():
    """Hàm chính"""
    # Cấu hình đường dẫn
    csv_file = "/Users/tranhoangnhat/Desktop/untitled folder/Dehues5K/Test_ImageCaptioning.csv"
    expected_start_line = 1
    expected_end_line = 1727
    
    # Thực hiện kiểm tra
    missing_lines = check_missing_test_images(csv_file, expected_start_line, expected_end_line)
    
    if missing_lines:
        print(f"\n⚠️  CẦN BỔ SUNG: {len(missing_lines)} line_number")
        print("💡 Sử dụng script insert_missing_test_images.py để bổ sung")
    else:
        print(f"\n🎉 HOÀN HẢO! Test dataset đã đủ {expected_end_line} ảnh")

if __name__ == "__main__":
    main()
