#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📊 SIMPLE PATTERN ANALYSIS
================================================================================
Script phân tích đơn giản số lượng ảnh train/test/valid trong mỗi bin (Pattern)
cho cả DEHUES5K và DEHUES3K

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os

def analyze_dataset(df, dataset_name):
    """Phân tích một dataset"""
    print(f"\n📊 PHÂN TÍCH CHI TIẾT - {dataset_name}")
    print("=" * 80)
    
    # Chuẩn hóa Data type
    df['Data type'] = df['Data type'].str.lower()
    
    total = len(df)
    print(f"📈 Tổng số dòng: {total:,}")
    
    # Phân bố theo Data type
    print(f"\n📋 PHÂN BỐ THEO DATA TYPE:")
    print("-" * 50)
    data_type_counts = df['Data type'].value_counts()
    for data_type, count in data_type_counts.items():
        percentage = (count / total) * 100
        print(f"   {data_type.upper()}: {count:,} ảnh ({percentage:.1f}%)")
    
    # Phân bố theo Pattern
    print(f"\n📋 PHÂN BỐ THEO PATTERN:")
    print("-" * 50)
    pattern_counts = df['Pattern'].value_counts().sort_index()
    for pattern, count in pattern_counts.items():
        percentage = (count / total) * 100
        print(f"   {pattern}: {count:,} ảnh ({percentage:.1f}%)")
    
    # Chi tiết theo Pattern và Data type
    print(f"\n📋 CHI TIẾT THEO PATTERN VÀ DATA TYPE:")
    print("-" * 80)
    
    # Tạo bảng cross-tabulation
    cross_tab = pd.crosstab(df['Pattern'], df['Data type'], margins=True)
    
    # Hiển thị bảng
    print("Pattern".ljust(15), end="")
    for col in cross_tab.columns:
        print(f"{col.upper().ljust(10)}", end="")
    print("TOTAL".ljust(10))
    print("-" * 80)
    
    for pattern in cross_tab.index[:-1]:  # Bỏ qua dòng 'All'
        print(f"{pattern.ljust(15)}", end="")
        for col in cross_tab.columns:
            count = cross_tab.loc[pattern, col]
            print(f"{count:,}".ljust(10), end="")
        print()
    
    # Dòng tổng
    print("-" * 80)
    print("TOTAL".ljust(15), end="")
    for col in cross_tab.columns:
        count = cross_tab.loc['All', col]
        print(f"{count:,}".ljust(10), end="")
    print()
    
    # Phân tích phần trăm
    print(f"\n📋 PHẦN TRĂM THEO PATTERN VÀ DATA TYPE:")
    print("-" * 80)
    
    cross_tab_pct = pd.crosstab(df['Pattern'], df['Data type'], normalize='index') * 100
    
    print("Pattern".ljust(15), end="")
    for col in cross_tab_pct.columns:
        print(f"{col.upper().ljust(10)}", end="")
    print()
    print("-" * 80)
    
    for pattern in cross_tab_pct.index:
        print(f"{pattern.ljust(15)}", end="")
        for col in cross_tab_pct.columns:
            pct = cross_tab_pct.loc[pattern, col]
            print(f"{pct:.1f}%".ljust(10), end="")
        print()
    
    # Thống kê chi tiết cho mỗi Pattern
    print(f"\n📋 THỐNG KÊ CHI TIẾT TỪNG PATTERN:")
    print("-" * 80)
    
    for pattern in sorted(df['Pattern'].unique()):
        pattern_data = df[df['Pattern'] == pattern]
        pattern_total = len(pattern_data)
        
        print(f"\n🔸 {pattern} ({pattern_total:,} ảnh):")
        
        for data_type in ['train', 'test', 'valid']:
            count = len(pattern_data[pattern_data['Data type'] == data_type])
            pct_of_pattern = (count / pattern_total) * 100 if pattern_total > 0 else 0
            pct_of_total = (count / total) * 100
            
            print(f"   {data_type.upper()}: {count:,} ảnh ({pct_of_pattern:.1f}% của {pattern}, {pct_of_total:.1f}% tổng)")
    
    return cross_tab, cross_tab_pct

def create_comparison_table(df_5k, df_3k):
    """Tạo bảng so sánh 5K và 3K"""
    print(f"\n📊 BẢNG SO SÁNH 5K VÀ 3K")
    print("=" * 120)
    
    # Chuẩn hóa Data type
    df_5k['Data type'] = df_5k['Data type'].str.lower()
    df_3k['Data type'] = df_3k['Data type'].str.lower()
    
    # Tạo bảng tổng hợp
    summary_data = []
    
    for dataset_name, df in [("DEHUES5K", df_5k), ("DEHUES3K", df_3k)]:
        total = len(df)
        
        # Tổng theo Data type
        train_count = len(df[df['Data type'] == 'train'])
        test_count = len(df[df['Data type'] == 'test'])
        valid_count = len(df[df['Data type'] == 'valid'])
        
        summary_data.append({
            'Dataset': dataset_name,
            'Total': f"{total:,}",
            'Train': f"{train_count:,} ({train_count/total*100:.1f}%)",
            'Test': f"{test_count:,} ({test_count/total*100:.1f}%)",
            'Valid': f"{valid_count:,} ({valid_count/total*100:.1f}%)"
        })
        
        # Chi tiết theo Pattern
        for pattern in sorted(df['Pattern'].unique()):
            pattern_data = df[df['Pattern'] == pattern]
            pattern_total = len(pattern_data)
            
            train_p = len(pattern_data[pattern_data['Data type'] == 'train'])
            test_p = len(pattern_data[pattern_data['Data type'] == 'test'])
            valid_p = len(pattern_data[pattern_data['Data type'] == 'valid'])
            
            summary_data.append({
                'Dataset': f"  └─ {pattern}",
                'Total': f"{pattern_total:,}",
                'Train': f"{train_p:,} ({train_p/pattern_total*100:.1f}%)",
                'Test': f"{test_p:,} ({test_p/pattern_total*100:.1f}%)",
                'Valid': f"{valid_p:,} ({valid_p/pattern_total*100:.1f}%)"
            })
    
    # Hiển thị bảng
    print(f"{'Dataset':<25} {'Total':<15} {'Train':<25} {'Test':<25} {'Valid':<25}")
    print("-" * 120)
    
    for row in summary_data:
        print(f"{row['Dataset']:<25} {row['Total']:<15} {row['Train']:<25} {row['Test']:<25} {row['Valid']:<25}")

def main():
    print("🚀 BẮT ĐẦU PHÂN TÍCH CHI TIẾT THEO PATTERN")
    print("=" * 80)
    
    # Đường dẫn file
    file_5k = "Xử lý Annotation/5K/Label5K_sorted_by_annotation_id.csv"
    file_3k = "Xử lý Annotation/3K/Label3K_sorted_by_annotation_id.csv"
    
    # Kiểm tra file tồn tại
    if not os.path.exists(file_5k):
        print(f"❌ Không tìm thấy file: {file_5k}")
        return
    
    if not os.path.exists(file_3k):
        print(f"❌ Không tìm thấy file: {file_3k}")
        return
    
    # Đọc dữ liệu
    print("📖 Đang đọc dữ liệu...")
    df_5k = pd.read_csv(file_5k)
    df_3k = pd.read_csv(file_3k)
    
    print(f"✅ DEHUES5K: {len(df_5k):,} dòng")
    print(f"✅ DEHUES3K: {len(df_3k):,} dòng")
    
    # Phân tích từng dataset
    cross_tab_5k, cross_tab_pct_5k = analyze_dataset(df_5k, "DEHUES5K")
    cross_tab_3k, cross_tab_pct_3k = analyze_dataset(df_3k, "DEHUES3K")
    
    # Tạo bảng so sánh
    create_comparison_table(df_5k, df_3k)
    
    # Lưu kết quả vào file
    print(f"\n💾 Đang lưu kết quả phân tích...")
    
    # Lưu bảng cross-tabulation
    with pd.ExcelWriter('Xử lý Annotation/pattern_analysis_detailed.xlsx', engine='openpyxl') as writer:
        cross_tab_5k.to_excel(writer, sheet_name='5K_Counts')
        cross_tab_pct_5k.to_excel(writer, sheet_name='5K_Percentages')
        cross_tab_3k.to_excel(writer, sheet_name='3K_Counts')
        cross_tab_pct_3k.to_excel(writer, sheet_name='3K_Percentages')
    
    print(f"✅ Đã lưu kết quả vào: Xử lý Annotation/pattern_analysis_detailed.xlsx")
    
    print("\n" + "=" * 80)
    print("🎉 HOÀN THÀNH PHÂN TÍCH CHI TIẾT THEO PATTERN!")

if __name__ == "__main__":
    main()


