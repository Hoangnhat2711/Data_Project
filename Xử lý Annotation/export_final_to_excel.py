#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📊 EXPORT FINAL DATASETS TO EXCEL
================================================================================
Script xuất 2 file CSV cuối cùng (đã normalize + có .jpg) thành Excel

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows

def create_excel_with_formatting(df_5k, df_3k, output_file):
    """Tạo file Excel với formatting đẹp"""
    print("📊 Đang tạo file Excel với formatting...")
    
    # Tạo workbook
    wb = Workbook()
    
    # Xóa sheet mặc định
    wb.remove(wb.active)
    
    # Tạo sheet cho DEHUES5K
    ws_5k = wb.create_sheet("DEHUES5K", 0)
    ws_5k.title = "DEHUES5K"
    
    # Tạo sheet cho DEHUES3K
    ws_3k = wb.create_sheet("DEHUES3K", 1)
    ws_3k.title = "DEHUES3K"
    
    # Tạo sheet tổng hợp
    ws_summary = wb.create_sheet("Summary", 2)
    ws_summary.title = "Summary"
    
    # Định nghĩa style
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    center_alignment = Alignment(horizontal="center", vertical="center")
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # Xuất DEHUES5K
    print("📝 Đang xuất DEHUES5K...")
    for r in dataframe_to_rows(df_5k, index=False, header=True):
        ws_5k.append(r)
    
    # Format header cho DEHUES5K
    for cell in ws_5k[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_alignment
        cell.border = border
    
    # Format data cho DEHUES5K
    for row in ws_5k.iter_rows(min_row=2, max_row=ws_5k.max_row):
        for cell in row:
            cell.border = border
            if cell.column in [ws_5k.max_column-1, ws_5k.max_column]:  # Cột mean và std
                cell.number_format = '0.0000'
    
    # Auto-fit columns cho DEHUES5K
    for column in ws_5k.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws_5k.column_dimensions[column_letter].width = adjusted_width
    
    # Xuất DEHUES3K
    print("📝 Đang xuất DEHUES3K...")
    for r in dataframe_to_rows(df_3k, index=False, header=True):
        ws_3k.append(r)
    
    # Format header cho DEHUES3K
    for cell in ws_3k[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_alignment
        cell.border = border
    
    # Format data cho DEHUES3K
    for row in ws_3k.iter_rows(min_row=2, max_row=ws_3k.max_row):
        for cell in row:
            cell.border = border
            if cell.column in [ws_3k.max_column-1, ws_3k.max_column]:  # Cột mean và std
                cell.number_format = '0.0000'
    
    # Auto-fit columns cho DEHUES3K
    for column in ws_3k.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws_3k.column_dimensions[column_letter].width = adjusted_width
    
    # Tạo sheet Summary
    print("📝 Đang tạo Summary...")
    create_summary_sheet(ws_summary, df_5k, df_3k, header_font, header_fill, center_alignment, border)
    
    # Lưu file
    print(f"💾 Đang lưu {output_file}...")
    wb.save(output_file)
    
    return True

def create_summary_sheet(ws, df_5k, df_3k, header_font, header_fill, center_alignment, border):
    """Tạo sheet Summary với thống kê tổng hợp"""
    
    # Tiêu đề
    ws['A1'] = "TỔNG HỢP DỮ LIỆU CUỐI CÙNG (NORMALIZED + JPG)"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:D1')
    
    # Thống kê cơ bản
    ws['A3'] = "THỐNG KÊ CƠ BẢN"
    ws['A3'].font = Font(bold=True, size=14)
    
    # Headers
    headers = ['Dataset', 'Tổng dòng', 'Tổng ảnh', 'Train', 'Test', 'Valid']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=4, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_alignment
        cell.border = border
    
    # Dữ liệu DEHUES5K
    train_5k = len(df_5k[df_5k['Data type'] == 'Train'])
    test_5k = len(df_5k[df_5k['Data type'] == 'Test'])
    valid_5k = len(df_5k[df_5k['Data type'] == 'Valid'])
    unique_images_5k = df_5k['name_converted'].nunique()
    
    data_5k = ['DEHUES5K', len(df_5k), unique_images_5k, train_5k, test_5k, valid_5k]
    for col, value in enumerate(data_5k, 1):
        cell = ws.cell(row=5, column=col, value=value)
        cell.border = border
        if col > 1:  # Các cột số
            cell.alignment = center_alignment
    
    # Dữ liệu DEHUES3K
    train_3k = len(df_3k[df_3k['Data type'] == 'train'])
    test_3k = len(df_3k[df_3k['Data type'] == 'test'])
    valid_3k = len(df_3k[df_3k['Data type'] == 'valid'])
    unique_images_3k = df_3k['name_converted'].nunique()
    
    data_3k = ['DEHUES3K', len(df_3k), unique_images_3k, train_3k, test_3k, valid_3k]
    for col, value in enumerate(data_3k, 1):
        cell = ws.cell(row=6, column=col, value=value)
        cell.border = border
        if col > 1:  # Các cột số
            cell.alignment = center_alignment
    
    # Thống kê normalize
    ws['A8'] = "THỐNG KÊ NORMALIZE (MEAN & STD)"
    ws['A8'].font = Font(bold=True, size=14)
    
    # Headers cho normalize
    norm_headers = ['Dataset', 'Mean Min', 'Mean Max', 'Mean Avg', 'Std Min', 'Std Max', 'Std Avg']
    for col, header in enumerate(norm_headers, 1):
        cell = ws.cell(row=9, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_alignment
        cell.border = border
    
    # Dữ liệu normalize DEHUES5K
    norm_data_5k = [
        'DEHUES5K',
        f"{df_5k['mean'].min():.4f}",
        f"{df_5k['mean'].max():.4f}",
        f"{df_5k['mean'].mean():.4f}",
        f"{df_5k['std'].min():.4f}",
        f"{df_5k['std'].max():.4f}",
        f"{df_5k['std'].mean():.4f}"
    ]
    for col, value in enumerate(norm_data_5k, 1):
        cell = ws.cell(row=10, column=col, value=value)
        cell.border = border
        cell.alignment = center_alignment
    
    # Dữ liệu normalize DEHUES3K
    norm_data_3k = [
        'DEHUES3K',
        f"{df_3k['mean'].min():.4f}",
        f"{df_3k['mean'].max():.4f}",
        f"{df_3k['mean'].mean():.4f}",
        f"{df_3k['std'].min():.4f}",
        f"{df_3k['std'].max():.4f}",
        f"{df_3k['std'].mean():.4f}"
    ]
    for col, value in enumerate(norm_data_3k, 1):
        cell = ws.cell(row=11, column=col, value=value)
        cell.border = border
        cell.alignment = center_alignment
    
    # Thông tin về JPG suffix
    ws['A13'] = "THÔNG TIN JPG SUFFIX"
    ws['A13'].font = Font(bold=True, size=14)
    
    # Kiểm tra JPG suffix
    jpg_5k = df_5k['name_converted'].str.endswith('.jpg').sum()
    jpg_3k = df_3k['name_converted'].str.endswith('.jpg').sum()
    
    ws['A14'] = f"DEHUES5K: {jpg_5k}/{len(df_5k)} tên ảnh có .jpg ({jpg_5k/len(df_5k)*100:.1f}%)"
    ws['A15'] = f"DEHUES3K: {jpg_3k}/{len(df_3k)} tên ảnh có .jpg ({jpg_3k/len(df_3k)*100:.1f}%)"
    
    # Auto-fit columns
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 30)
        ws.column_dimensions[column_letter].width = adjusted_width

def main():
    print("🚀 BẮT ĐẦU XUẤT FINAL DATASETS TO EXCEL")
    print("=" * 80)
    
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
    
    # Kiểm tra JPG suffix
    jpg_5k = df_5k['name_converted'].str.endswith('.jpg').sum()
    jpg_3k = df_3k['name_converted'].str.endswith('.jpg').sum()
    print(f"📸 DEHUES5K: {jpg_5k}/{len(df_5k)} tên ảnh có .jpg")
    print(f"📸 DEHUES3K: {jpg_3k}/{len(df_3k)} tên ảnh có .jpg")
    
    # Tạo Excel
    success = create_excel_with_formatting(df_5k, df_3k, output_file)
    
    if success:
        print("\n" + "=" * 80)
        print("🎉 HOÀN THÀNH XUẤT EXCEL!")
        print(f"📁 File: {output_file}")
        print("\n📊 Nội dung:")
        print("   - Sheet DEHUES5K: Dữ liệu 5K đã normalize + .jpg")
        print("   - Sheet DEHUES3K: Dữ liệu 3K đã normalize + .jpg")
        print("   - Sheet Summary: Thống kê tổng hợp")
        print("\n✨ Features:")
        print("   - Formatting đẹp với header màu xanh")
        print("   - Mean/Std được format 4 chữ số thập phân")
        print("   - Auto-fit columns")
        print("   - Border cho tất cả cells")
        print("   - Tên ảnh đã có hậu tố .jpg")
    else:
        print("❌ Có lỗi khi tạo file Excel")

if __name__ == "__main__":
    main()


