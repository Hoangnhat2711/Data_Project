#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📊 SIMPLE EXCEL EXPORT
================================================================================
Script xuất 2 file CSV cuối cùng thành Excel đơn giản

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os

def main():
    print("🚀 XUẤT EXCEL ĐƠN GIẢN")
    print("=" * 50)
    
    # Đường dẫn file
    file_5k = "Xử lý Annotation/5K/Label5K_normalized_with_jpg.csv"
    file_3k = "Xử lý Annotation/3K/Label3K_normalized_with_jpg.csv"
    output_file = "Xử lý Annotation/Final_Datasets.xlsx"
    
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
    
    # Tạo Excel với pandas
    print("📊 Đang tạo Excel...")
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        df_5k.to_excel(writer, sheet_name='DEHUES5K', index=False)
        df_3k.to_excel(writer, sheet_name='DEHUES3K', index=False)
        
        # Tạo sheet Summary
        summary_data = {
            'Dataset': ['DEHUES5K', 'DEHUES3K'],
            'Total_Rows': [len(df_5k), len(df_3k)],
            'Unique_Images': [df_5k['name_converted'].nunique(), df_3k['name_converted'].nunique()],
            'Train': [len(df_5k[df_5k['Data type'] == 'Train']), len(df_3k[df_3k['Data type'] == 'train'])],
            'Test': [len(df_5k[df_5k['Data type'] == 'Test']), len(df_3k[df_3k['Data type'] == 'test'])],
            'Valid': [len(df_5k[df_5k['Data type'] == 'Valid']), len(df_3k[df_3k['Data type'] == 'valid'])],
            'Mean_Min': [f"{df_5k['mean'].min():.4f}", f"{df_3k['mean'].min():.4f}"],
            'Mean_Max': [f"{df_5k['mean'].max():.4f}", f"{df_3k['mean'].max():.4f}"],
            'Std_Min': [f"{df_5k['std'].min():.4f}", f"{df_3k['std'].min():.4f}"],
            'Std_Max': [f"{df_5k['std'].max():.4f}", f"{df_3k['std'].max():.4f}"]
        }
        
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
    
    print(f"✅ Đã tạo thành công: {output_file}")
    print("\n📊 Nội dung:")
    print("   - Sheet DEHUES5K: Dữ liệu 5K đã normalize + .jpg")
    print("   - Sheet DEHUES3K: Dữ liệu 3K đã normalize + .jpg") 
    print("   - Sheet Summary: Thống kê tổng hợp")

if __name__ == "__main__":
    main()


