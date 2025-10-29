#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🔄 SORT BY ANNOTATION ID
================================================================================
Script sắp xếp lại các file CSV theo Annotation_id

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os

def sort_csv_by_annotation_id(input_file, output_file):
    """Sắp xếp file CSV theo Annotation_id"""
    print(f"📖 Đang đọc {input_file}...")
    
    try:
        df = pd.read_csv(input_file)
        print(f"✅ Đã load {len(df)} dòng")
        
        # Kiểm tra cột Annotation_id có tồn tại không
        if 'Annotation_id' not in df.columns:
            print(f"❌ Lỗi: Cột 'Annotation_id' không tồn tại trong {input_file}")
            return False
        
        # Sắp xếp theo Annotation_id (bỏ qua NaN values)
        print("🔄 Đang sắp xếp theo Annotation_id...")
        df_sorted = df.sort_values('Annotation_id', na_position='last')
        
        # Lưu file đã sắp xếp
        print(f"💾 Đang lưu {output_file}...")
        df_sorted.to_csv(output_file, index=False)
        
        # Thống kê
        valid_annotations = df_sorted['Annotation_id'].notna().sum()
        print(f"✅ Đã sắp xếp {len(df_sorted)} dòng")
        print(f"   - Có Annotation_id: {valid_annotations} dòng")
        print(f"   - Không có Annotation_id: {len(df_sorted) - valid_annotations} dòng")
        
        # Hiển thị vài dòng đầu
        print(f"\n📋 5 dòng đầu tiên sau khi sắp xếp:")
        print("-" * 80)
        sample = df_sorted[['name_converted', 'Annotation_id', 'person_id']].head(5)
        for idx, row in sample.iterrows():
            print(f"{row['name_converted']} | Annotation {row['Annotation_id']} | Person {row['person_id']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Lỗi khi xử lý {input_file}: {e}")
        return False

def main():
    print("🚀 BẮT ĐẦU SẮP XẾP THEO ANNOTATION ID")
    print("=" * 80)
    
    # Xử lý DEHUES3K
    print("\n📊 XỬ LÝ DEHUES3K:")
    print("-" * 50)
    input_3k = "3K/Label3K_with_annotation_id.csv"
    output_3k = "3K/Label3K_sorted_by_annotation_id.csv"
    
    if os.path.exists(input_3k):
        success_3k = sort_csv_by_annotation_id(input_3k, output_3k)
        if success_3k:
            print(f"✅ DEHUES3K: {output_3k}")
        else:
            print(f"❌ DEHUES3K: Lỗi khi xử lý")
    else:
        print(f"❌ Không tìm thấy file {input_3k}")
    
    # Xử lý DEHUES5K
    print("\n📊 XỬ LÝ DEHUES5K:")
    print("-" * 50)
    input_5k = "5K/Label5K_with_annotation_id.csv"
    output_5k = "5K/Label5K_sorted_by_annotation_id.csv"
    
    if os.path.exists(input_5k):
        success_5k = sort_csv_by_annotation_id(input_5k, output_5k)
        if success_5k:
            print(f"✅ DEHUES5K: {output_5k}")
        else:
            print(f"❌ DEHUES5K: Lỗi khi xử lý")
    else:
        print(f"❌ Không tìm thấy file {input_5k}")
    
    print("\n" + "=" * 80)
    print("🎉 HOÀN THÀNH SẮP XẾP THEO ANNOTATION ID!")

if __name__ == "__main__":
    main()


