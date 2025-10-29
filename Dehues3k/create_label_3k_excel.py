#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📊 CREATE LABEL 3K EXCEL - DEHUES3K
================================================================================
Script tạo file Excel cho Label 3K với các sheet phân chia train/test/validation

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils.dataframe import dataframe_to_rows

def create_label_3k_excel():
    """Tạo file Excel cho Label 3K"""
    
    print("🚀 BẮT ĐẦU TẠO LABEL 3K EXCEL")
    print("=" * 80)
    
    # Đọc file CSV
    print("📖 Đang đọc Label 3K.csv...")
    df = pd.read_csv('Label 3K.csv')
    print(f"✅ Đã load {len(df)} dòng dữ liệu")
    
    # Tạo workbook
    wb = Workbook()
    
    # Xóa sheet mặc định
    wb.remove(wb.active)
    
    # 1. Sheet tổng quan
    print("📊 Tạo sheet tổng quan...")
    ws_overview = wb.create_sheet("Tổng quan")
    ws_overview['A1'] = "LABEL 3K - TỔNG QUAN PHÂN CHIA TRAIN/TEST/VALIDATION"
    ws_overview['A1'].font = Font(bold=True, size=16)
    ws_overview.merge_cells('A1:F1')
    
    # Thống kê tổng
    total_data = len(df)
    train_data = len(df[df['Data type'] == 'train'])
    test_data = len(df[df['Data type'] == 'test'])
    valid_data = len(df[df['Data type'] == 'valid'])
    
    overview_data = [
        ["Chỉ số", "Số lượng", "Tỷ lệ (%)"],
        ["Tổng số ảnh", f"{total_data:,}", "100.0"],
        ["Train", f"{train_data:,}", f"{train_data/total_data*100:.1f}"],
        ["Test", f"{test_data:,}", f"{test_data/total_data*100:.1f}"],
        ["Valid", f"{valid_data:,}", f"{valid_data/total_data*100:.1f}"]
    ]
    
    for row_idx, row_data in enumerate(overview_data, 3):
        for col_idx, value in enumerate(row_data, 1):
            cell = ws_overview.cell(row=row_idx, column=col_idx, value=value)
            if row_idx == 3:  # Header
                cell.font = Font(bold=True)
                cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # 2. Sheet phân bố theo Pattern
    print("📊 Tạo sheet phân bố theo Pattern...")
    ws_pattern = wb.create_sheet("Phân bố theo Pattern")
    ws_pattern['A1'] = "PHÂN BỐ THEO PATTERN - DEHUES3K"
    ws_pattern['A1'].font = Font(bold=True, size=16)
    ws_pattern.merge_cells('A1:F1')
    
    # Thống kê theo Pattern
    pattern_stats = df.groupby(['Pattern', 'Data type']).size().unstack(fill_value=0)
    pattern_stats['Total'] = pattern_stats.sum(axis=1)
    pattern_stats['Train_%'] = (pattern_stats['train'] / pattern_stats['Total'] * 100).round(1)
    pattern_stats['Test_%'] = (pattern_stats['test'] / pattern_stats['Total'] * 100).round(1)
    pattern_stats['Valid_%'] = (pattern_stats['valid'] / pattern_stats['Total'] * 100).round(1)
    
    # Headers
    headers = ["Pattern", "Train", "Train %", "Test", "Test %", "Valid", "Valid %", "Total"]
    for col_idx, header in enumerate(headers, 1):
        cell = ws_pattern.cell(row=3, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    for row_idx, (pattern, row) in enumerate(pattern_stats.iterrows(), 4):
        ws_pattern.cell(row=row_idx, column=1, value=pattern)
        ws_pattern.cell(row=row_idx, column=2, value=row['train'])
        ws_pattern.cell(row=row_idx, column=3, value=f"{row['Train_%']:.1f}%")
        ws_pattern.cell(row=row_idx, column=4, value=row['test'])
        ws_pattern.cell(row=row_idx, column=5, value=f"{row['Test_%']:.1f}%")
        ws_pattern.cell(row=row_idx, column=6, value=row['valid'])
        ws_pattern.cell(row=row_idx, column=7, value=f"{row['Valid_%']:.1f}%")
        ws_pattern.cell(row=row_idx, column=8, value=row['Total'])
    
    # 3. Sheet Train
    print("📊 Tạo sheet Train...")
    ws_train = wb.create_sheet("Train")
    train_df = df[df['Data type'] == 'train'].copy()
    train_df = train_df.drop('Data type', axis=1)  # Bỏ cột Data type
    
    # Headers
    headers = list(train_df.columns)
    for col_idx, header in enumerate(headers, 1):
        cell = ws_train.cell(row=1, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    for row_idx, (_, row) in enumerate(train_df.iterrows(), 2):
        for col_idx, value in enumerate(row, 1):
            ws_train.cell(row=row_idx, column=col_idx, value=value)
    
    # 4. Sheet Test
    print("📊 Tạo sheet Test...")
    ws_test = wb.create_sheet("Test")
    test_df = df[df['Data type'] == 'test'].copy()
    test_df = test_df.drop('Data type', axis=1)
    
    # Headers
    for col_idx, header in enumerate(headers, 1):
        cell = ws_test.cell(row=1, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    for row_idx, (_, row) in enumerate(test_df.iterrows(), 2):
        for col_idx, value in enumerate(row, 1):
            ws_test.cell(row=row_idx, column=col_idx, value=value)
    
    # 5. Sheet Validation
    print("📊 Tạo sheet Validation...")
    ws_valid = wb.create_sheet("Validation")
    valid_df = df[df['Data type'] == 'valid'].copy()
    valid_df = valid_df.drop('Data type', axis=1)
    
    # Headers
    for col_idx, header in enumerate(headers, 1):
        cell = ws_valid.cell(row=1, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    for row_idx, (_, row) in enumerate(valid_df.iterrows(), 2):
        for col_idx, value in enumerate(row, 1):
            ws_valid.cell(row=row_idx, column=col_idx, value=value)
    
    # 6. Sheet thống kê chi tiết
    print("📊 Tạo sheet thống kê chi tiết...")
    ws_stats = wb.create_sheet("Thống kê chi tiết")
    ws_stats['A1'] = "THỐNG KÊ CHI TIẾT - DEHUES3K"
    ws_stats['A1'].font = Font(bold=True, size=16)
    ws_stats.merge_cells('A1:F1')
    
    # Thống kê theo Pattern chi tiết
    stats_data = [
        ["Pattern", "Train", "Test", "Valid", "Total", "Train%", "Test%", "Valid%"]
    ]
    
    for pattern in sorted(df['Pattern'].unique()):
        pattern_df = df[df['Pattern'] == pattern]
        train_count = len(pattern_df[pattern_df['Data type'] == 'train'])
        test_count = len(pattern_df[pattern_df['Data type'] == 'test'])
        valid_count = len(pattern_df[pattern_df['Data type'] == 'valid'])
        total_count = len(pattern_df)
        
        stats_data.append([
            pattern,
            train_count,
            test_count,
            valid_count,
            total_count,
            f"{train_count/total_count*100:.1f}%",
            f"{test_count/total_count*100:.1f}%",
            f"{valid_count/total_count*100:.1f}%"
        ])
    
    for row_idx, row_data in enumerate(stats_data, 3):
        for col_idx, value in enumerate(row_data, 1):
            cell = ws_stats.cell(row=row_idx, column=col_idx, value=value)
            if row_idx == 3:  # Header
                cell.font = Font(bold=True)
                cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Auto-fit columns cho tất cả sheets
    print("🔧 Đang auto-fit columns...")
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        for col in range(1, ws.max_column + 1):
            max_length = 0
            column_letter = chr(64 + col)
            for row in range(1, min(ws.max_row + 1, 1000)):  # Giới hạn để tránh chậm
                try:
                    cell = ws.cell(row=row, column=col)
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width
    
    # Lưu file
    output_file = "Label 3K.xlsx"
    print(f"💾 Đang lưu file {output_file}...")
    wb.save(output_file)
    
    print("=" * 80)
    print("🎉 HOÀN THÀNH TẠO LABEL 3K EXCEL!")
    print(f"📁 File: {output_file}")
    print(f"📊 Sheets: {len(wb.sheetnames)} sheets")
    print("   - Tổng quan")
    print("   - Phân bố theo Pattern") 
    print("   - Train")
    print("   - Test")
    print("   - Validation")
    print("   - Thống kê chi tiết")

if __name__ == "__main__":
    create_label_3k_excel()
"""
📊 CREATE LABEL 3K EXCEL - DEHUES3K
================================================================================
Script tạo file Excel cho Label 3K với các sheet phân chia train/test/validation

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils.dataframe import dataframe_to_rows

def create_label_3k_excel():
    """Tạo file Excel cho Label 3K"""
    
    print("🚀 BẮT ĐẦU TẠO LABEL 3K EXCEL")
    print("=" * 80)
    
    # Đọc file CSV
    print("📖 Đang đọc Label 3K.csv...")
    df = pd.read_csv('Label 3K.csv')
    print(f"✅ Đã load {len(df)} dòng dữ liệu")
    
    # Tạo workbook
    wb = Workbook()
    
    # Xóa sheet mặc định
    wb.remove(wb.active)
    
    # 1. Sheet tổng quan
    print("📊 Tạo sheet tổng quan...")
    ws_overview = wb.create_sheet("Tổng quan")
    ws_overview['A1'] = "LABEL 3K - TỔNG QUAN PHÂN CHIA TRAIN/TEST/VALIDATION"
    ws_overview['A1'].font = Font(bold=True, size=16)
    ws_overview.merge_cells('A1:F1')
    
    # Thống kê tổng
    total_data = len(df)
    train_data = len(df[df['Data type'] == 'train'])
    test_data = len(df[df['Data type'] == 'test'])
    valid_data = len(df[df['Data type'] == 'valid'])
    
    overview_data = [
        ["Chỉ số", "Số lượng", "Tỷ lệ (%)"],
        ["Tổng số ảnh", f"{total_data:,}", "100.0"],
        ["Train", f"{train_data:,}", f"{train_data/total_data*100:.1f}"],
        ["Test", f"{test_data:,}", f"{test_data/total_data*100:.1f}"],
        ["Valid", f"{valid_data:,}", f"{valid_data/total_data*100:.1f}"]
    ]
    
    for row_idx, row_data in enumerate(overview_data, 3):
        for col_idx, value in enumerate(row_data, 1):
            cell = ws_overview.cell(row=row_idx, column=col_idx, value=value)
            if row_idx == 3:  # Header
                cell.font = Font(bold=True)
                cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # 2. Sheet phân bố theo Pattern
    print("📊 Tạo sheet phân bố theo Pattern...")
    ws_pattern = wb.create_sheet("Phân bố theo Pattern")
    ws_pattern['A1'] = "PHÂN BỐ THEO PATTERN - DEHUES3K"
    ws_pattern['A1'].font = Font(bold=True, size=16)
    ws_pattern.merge_cells('A1:F1')
    
    # Thống kê theo Pattern
    pattern_stats = df.groupby(['Pattern', 'Data type']).size().unstack(fill_value=0)
    pattern_stats['Total'] = pattern_stats.sum(axis=1)
    pattern_stats['Train_%'] = (pattern_stats['train'] / pattern_stats['Total'] * 100).round(1)
    pattern_stats['Test_%'] = (pattern_stats['test'] / pattern_stats['Total'] * 100).round(1)
    pattern_stats['Valid_%'] = (pattern_stats['valid'] / pattern_stats['Total'] * 100).round(1)
    
    # Headers
    headers = ["Pattern", "Train", "Train %", "Test", "Test %", "Valid", "Valid %", "Total"]
    for col_idx, header in enumerate(headers, 1):
        cell = ws_pattern.cell(row=3, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    for row_idx, (pattern, row) in enumerate(pattern_stats.iterrows(), 4):
        ws_pattern.cell(row=row_idx, column=1, value=pattern)
        ws_pattern.cell(row=row_idx, column=2, value=row['train'])
        ws_pattern.cell(row=row_idx, column=3, value=f"{row['Train_%']:.1f}%")
        ws_pattern.cell(row=row_idx, column=4, value=row['test'])
        ws_pattern.cell(row=row_idx, column=5, value=f"{row['Test_%']:.1f}%")
        ws_pattern.cell(row=row_idx, column=6, value=row['valid'])
        ws_pattern.cell(row=row_idx, column=7, value=f"{row['Valid_%']:.1f}%")
        ws_pattern.cell(row=row_idx, column=8, value=row['Total'])
    
    # 3. Sheet Train
    print("📊 Tạo sheet Train...")
    ws_train = wb.create_sheet("Train")
    train_df = df[df['Data type'] == 'train'].copy()
    train_df = train_df.drop('Data type', axis=1)  # Bỏ cột Data type
    
    # Headers
    headers = list(train_df.columns)
    for col_idx, header in enumerate(headers, 1):
        cell = ws_train.cell(row=1, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    for row_idx, (_, row) in enumerate(train_df.iterrows(), 2):
        for col_idx, value in enumerate(row, 1):
            ws_train.cell(row=row_idx, column=col_idx, value=value)
    
    # 4. Sheet Test
    print("📊 Tạo sheet Test...")
    ws_test = wb.create_sheet("Test")
    test_df = df[df['Data type'] == 'test'].copy()
    test_df = test_df.drop('Data type', axis=1)
    
    # Headers
    for col_idx, header in enumerate(headers, 1):
        cell = ws_test.cell(row=1, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    for row_idx, (_, row) in enumerate(test_df.iterrows(), 2):
        for col_idx, value in enumerate(row, 1):
            ws_test.cell(row=row_idx, column=col_idx, value=value)
    
    # 5. Sheet Validation
    print("📊 Tạo sheet Validation...")
    ws_valid = wb.create_sheet("Validation")
    valid_df = df[df['Data type'] == 'valid'].copy()
    valid_df = valid_df.drop('Data type', axis=1)
    
    # Headers
    for col_idx, header in enumerate(headers, 1):
        cell = ws_valid.cell(row=1, column=col_idx, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    for row_idx, (_, row) in enumerate(valid_df.iterrows(), 2):
        for col_idx, value in enumerate(row, 1):
            ws_valid.cell(row=row_idx, column=col_idx, value=value)
    
    # 6. Sheet thống kê chi tiết
    print("📊 Tạo sheet thống kê chi tiết...")
    ws_stats = wb.create_sheet("Thống kê chi tiết")
    ws_stats['A1'] = "THỐNG KÊ CHI TIẾT - DEHUES3K"
    ws_stats['A1'].font = Font(bold=True, size=16)
    ws_stats.merge_cells('A1:F1')
    
    # Thống kê theo Pattern chi tiết
    stats_data = [
        ["Pattern", "Train", "Test", "Valid", "Total", "Train%", "Test%", "Valid%"]
    ]
    
    for pattern in sorted(df['Pattern'].unique()):
        pattern_df = df[df['Pattern'] == pattern]
        train_count = len(pattern_df[pattern_df['Data type'] == 'train'])
        test_count = len(pattern_df[pattern_df['Data type'] == 'test'])
        valid_count = len(pattern_df[pattern_df['Data type'] == 'valid'])
        total_count = len(pattern_df)
        
        stats_data.append([
            pattern,
            train_count,
            test_count,
            valid_count,
            total_count,
            f"{train_count/total_count*100:.1f}%",
            f"{test_count/total_count*100:.1f}%",
            f"{valid_count/total_count*100:.1f}%"
        ])
    
    for row_idx, row_data in enumerate(stats_data, 3):
        for col_idx, value in enumerate(row_data, 1):
            cell = ws_stats.cell(row=row_idx, column=col_idx, value=value)
            if row_idx == 3:  # Header
                cell.font = Font(bold=True)
                cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Auto-fit columns cho tất cả sheets
    print("🔧 Đang auto-fit columns...")
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        for col in range(1, ws.max_column + 1):
            max_length = 0
            column_letter = chr(64 + col)
            for row in range(1, min(ws.max_row + 1, 1000)):  # Giới hạn để tránh chậm
                try:
                    cell = ws.cell(row=row, column=col)
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width
    
    # Lưu file
    output_file = "Label 3K.xlsx"
    print(f"💾 Đang lưu file {output_file}...")
    wb.save(output_file)
    
    print("=" * 80)
    print("🎉 HOÀN THÀNH TẠO LABEL 3K EXCEL!")
    print(f"📁 File: {output_file}")
    print(f"📊 Sheets: {len(wb.sheetnames)} sheets")
    print("   - Tổng quan")
    print("   - Phân bố theo Pattern") 
    print("   - Train")
    print("   - Test")
    print("   - Validation")
    print("   - Thống kê chi tiết")

if __name__ == "__main__":
    create_label_3k_excel()











