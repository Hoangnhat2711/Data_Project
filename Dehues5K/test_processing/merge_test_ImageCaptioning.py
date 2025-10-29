#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔗 MERGE TEST IMAGE CAPTIONING CSV FILES
================================================================================
Script để merge tất cả các file CSV test parts thành 1 file duy nhất
Tương tự như merge_train_ImageCaptioning.py nhưng cho test dataset

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os
from pathlib import Path

def merge_csv_files(input_folder, output_file, prefix="test_"):
    """
    Merge tất cả các file CSV test parts thành 1 file duy nhất
    
    Args:
        input_folder (str): Thư mục chứa các file CSV parts
        output_file (str): Đường dẫn file CSV output
        prefix (str): Prefix của file CSV (mặc định "test_")
    """
    print("🔗 MERGE TEST IMAGE CAPTIONING CSV FILES")
    print("=" * 80)
    print(f"📁 Input folder: {input_folder}")
    print(f"📄 Output file: {output_file}")
    print(f"🔍 Prefix: {prefix}")
    print("=" * 80)
    
    # Kiểm tra thư mục input
    if not os.path.exists(input_folder):
        print(f"❌ Thư mục không tồn tại: {input_folder}")
        return False
    
    # Tìm tất cả file CSV với prefix
    csv_files = []
    for file in os.listdir(input_folder):
        if file.startswith(prefix) and file.endswith('.csv'):
            csv_files.append(file)
    
    if not csv_files:
        print(f"❌ Không tìm thấy file CSV nào với prefix '{prefix}'")
        return False
    
    # Sắp xếp file theo tên
    csv_files.sort()
    print(f"📋 Tìm thấy {len(csv_files)} file CSV:")
    for i, file in enumerate(csv_files, 1):
        print(f"   {i}. {file}")
    
    # Đọc và merge các file CSV
    print("\n🔄 Đang merge các file CSV...")
    all_dataframes = []
    total_rows = 0
    
    for i, csv_file in enumerate(csv_files, 1):
        file_path = os.path.join(input_folder, csv_file)
        print(f"   📖 Đọc file {i}/{len(csv_files)}: {csv_file}")
        
        try:
            df = pd.read_csv(file_path)
            all_dataframes.append(df)
            total_rows += len(df)
            print(f"      ✅ {len(df)} rows")
        except Exception as e:
            print(f"      ❌ Lỗi đọc file: {e}")
            return False
    
    # Merge tất cả DataFrame
    print(f"\n🔗 Đang merge {len(all_dataframes)} DataFrame...")
    try:
        merged_df = pd.concat(all_dataframes, ignore_index=True)
        print(f"✅ Merge thành công: {len(merged_df)} rows")
    except Exception as e:
        print(f"❌ Lỗi merge: {e}")
        return False
    
    # Tạo thư mục output nếu chưa có
    output_dir = os.path.dirname(output_file)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Tạo thư mục: {output_dir}")
    
    # Lưu file merged
    print(f"\n💾 Đang lưu file merged...")
    try:
        merged_df.to_csv(output_file, index=False)
        print(f"✅ Lưu thành công: {output_file}")
    except Exception as e:
        print(f"❌ Lỗi lưu file: {e}")
        return False
    
    # Thống kê cuối cùng
    print("\n📊 THỐNG KÊ CUỐI CÙNG")
    print("=" * 80)
    print(f"📁 Input folder: {input_folder}")
    print(f"📄 Output file: {output_file}")
    print(f"🔢 Số file CSV đã merge: {len(csv_files)}")
    print(f"📊 Tổng số rows: {len(merged_df)}")
    print(f"📋 Columns: {list(merged_df.columns)}")
    
    # Kiểm tra line_number range
    if 'line_number' in merged_df.columns:
        min_line = merged_df['line_number'].min()
        max_line = merged_df['line_number'].max()
        unique_lines = merged_df['line_number'].nunique()
        print(f"🔢 Line number range: {min_line} - {max_line}")
        print(f"🔢 Unique line numbers: {unique_lines}")
    
    # Kiểm tra image_filename
    if 'image_filename' in merged_df.columns:
        unique_images = merged_df['image_filename'].nunique()
        print(f"🖼️  Unique images: {unique_images}")
    
    print("=" * 80)
    print("✅ HOÀN THÀNH MERGE TEST CSV!")
    print("=" * 80)
    
    return True

def main():
    """Hàm chính"""
    # Cấu hình đường dẫn
    base_folder = "/Users/tranhoangnhat/Desktop/untitled folder/Dehues5K"
    input_folder = os.path.join(base_folder, "ImageCaptioning_each_part_Test")
    output_file = os.path.join(base_folder, "Test_ImageCaptioning.csv")
    
    # Thực hiện merge
    success = merge_csv_files(input_folder, output_file, prefix="test_")
    
    if success:
        print("\n🎉 MERGE TEST CSV THÀNH CÔNG!")
    else:
        print("\n❌ MERGE TEST CSV THẤT BẠI!")

if __name__ == "__main__":
    main()
