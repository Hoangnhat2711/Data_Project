#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script merge tất cả các file CSV train parts thành 1 file tổng hợp
Tạo file Train_ImageCaptioning.csv từ các file train_*.csv
"""

import os
import pandas as pd
from pathlib import Path
import time

def merge_train_csv_files():
    """Merge tất cả các file CSV train parts"""
    
    print("=" * 80)
    print("🔄 MERGING TRAIN IMAGE CAPTIONING CSV FILES")
    print("=" * 80)
    print()
    
    # Đường dẫn thư mục chứa các file CSV parts
    input_folder = "ImageCaptioning_each_part_Train"
    output_file = "Train_ImageCaptioning.csv"
    
    # Kiểm tra thư mục input
    if not os.path.exists(input_folder):
        print(f"❌ Thư mục không tồn tại: {input_folder}")
        return False
    
    # Danh sách các file CSV cần merge (theo thứ tự)
    csv_files = [
        "train_1-2000.csv",
        "train_2001-2613.csv", 
        "train_2614-2693.csv",
        "train_2694-3004.csv",
        "train_3005-3444.csv",
        "train_3445-4000.csv"
    ]
    
    print("📋 Danh sách file CSV cần merge:")
    for i, filename in enumerate(csv_files, 1):
        file_path = os.path.join(input_folder, filename)
        if os.path.exists(file_path):
            # Đếm số dòng
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    line_count = sum(1 for line in f) - 1  # Trừ header
                print(f"  {i}. {filename} ✅ ({line_count:,} dòng)")
            except:
                print(f"  {i}. {filename} ✅ (không đếm được dòng)")
        else:
            print(f"  {i}. {filename} ❌ (không tồn tại)")
    
    print()
    
    # Bắt đầu merge
    print("🔄 Bắt đầu merge các file CSV...")
    start_time = time.time()
    
    all_dataframes = []
    total_rows = 0
    
    for i, filename in enumerate(csv_files, 1):
        file_path = os.path.join(input_folder, filename)
        
        if not os.path.exists(file_path):
            print(f"⚠️  Bỏ qua file không tồn tại: {filename}")
            continue
        
        try:
            print(f"📖 Đọc file {i}/{len(csv_files)}: {filename}")
            
            # Đọc CSV
            df = pd.read_csv(file_path)
            
            # Kiểm tra cấu trúc
            if i == 1:
                expected_columns = df.columns.tolist()
                print(f"   📊 Cấu trúc: {len(df.columns)} cột, {len(df):,} dòng")
                print(f"   📋 Cột: {', '.join(expected_columns)}")
            else:
                if df.columns.tolist() != expected_columns:
                    print(f"   ⚠️  Cảnh báo: Cấu trúc cột khác với file đầu tiên")
            
            all_dataframes.append(df)
            total_rows += len(df)
            
            print(f"   ✅ Đã đọc: {len(df):,} dòng")
            
        except Exception as e:
            print(f"   ❌ Lỗi đọc file {filename}: {e}")
            continue
    
    if not all_dataframes:
        print("❌ Không có file nào được đọc thành công!")
        return False
    
    print()
    print("🔄 Đang merge tất cả DataFrame...")
    
    # Merge tất cả DataFrame
    try:
        merged_df = pd.concat(all_dataframes, ignore_index=True)
        
        print(f"✅ Merge thành công!")
        print(f"   📊 Tổng số dòng: {len(merged_df):,}")
        print(f"   📋 Số cột: {len(merged_df.columns)}")
        
    except Exception as e:
        print(f"❌ Lỗi merge DataFrame: {e}")
        return False
    
    print()
    print("💾 Đang lưu file tổng hợp...")
    
    # Lưu file tổng hợp
    try:
        merged_df.to_csv(output_file, index=False, encoding='utf-8')
        
        # Kiểm tra file đã tạo
        if os.path.exists(output_file):
            file_size = os.path.getsize(output_file) / (1024 * 1024)  # MB
            print(f"✅ Đã lưu file: {output_file}")
            print(f"   📁 Kích thước: {file_size:.2f} MB")
            print(f"   📊 Số dòng: {len(merged_df):,}")
        else:
            print(f"❌ Không thể tạo file: {output_file}")
            return False
            
    except Exception as e:
        print(f"❌ Lỗi lưu file: {e}")
        return False
    
    # Thống kê cuối cùng
    elapsed_time = time.time() - start_time
    
    print()
    print("=" * 80)
    print("📊 THỐNG KÊ CUỐI CÙNG")
    print("=" * 80)
    print(f"⏱️  Thời gian xử lý: {elapsed_time:.2f} giây")
    print(f"📁 File đầu ra: {output_file}")
    print(f"📊 Tổng số dòng: {len(merged_df):,}")
    print(f"📋 Số cột: {len(merged_df.columns)}")
    print(f"💾 Kích thước file: {file_size:.2f} MB")
    
    # Thống kê theo line_number
    if 'line_number' in merged_df.columns:
        min_line = merged_df['line_number'].min()
        max_line = merged_df['line_number'].max()
        print(f"📈 Phạm vi line_number: {min_line} - {max_line}")
        
        # Đếm số ảnh unique
        unique_images = merged_df['image_filename'].nunique() if 'image_filename' in merged_df.columns else 0
        print(f"🖼️  Số ảnh unique: {unique_images:,}")
        
        # Đếm số người tổng cộng
        total_people = len(merged_df)
        print(f"👥 Tổng số người được phân tích: {total_people:,}")
    
    print("=" * 80)
    print("🎉 HOÀN THÀNH MERGE!")
    print("=" * 80)
    
    return True

def main():
    """Hàm main"""
    print("🚀 Bắt đầu merge train ImageCaptioning CSV files...")
    print()
    
    success = merge_train_csv_files()
    
    if success:
        print()
        print("✅ Merge thành công! File Train_ImageCaptioning.csv đã được tạo.")
    else:
        print()
        print("❌ Merge thất bại! Vui lòng kiểm tra lại các file input.")

if __name__ == "__main__":
    main()
