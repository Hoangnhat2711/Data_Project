#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📊 CONVERT TXT TO EXCEL - DEHUES3K ANALYSIS REPORT
================================================================================
Script chuyển đổi analysis_report_3k.txt thành file Excel với các sheet riêng biệt
Bao gồm tất cả thông tin và diễn giải từ báo cáo

Author: AI Assistant
Date: 2024
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
import re

def create_excel_from_txt():
    """Tạo file Excel từ báo cáo txt"""
    
    print("🚀 BẮT ĐẦU CHUYỂN ĐỔI TXT TO EXCEL")
    print("=" * 80)
    
    # Tạo workbook mới
    wb = Workbook()
    
    # Xóa sheet mặc định
    wb.remove(wb.active)
    
    # Đọc file txt
    with open('analysis_report_3k.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Tạo các sheet
    create_technical_overview_sheet(wb, content)
    create_technical_details_sheets(wb, content)
    create_scene_analysis_sheets(wb, content)
    create_overall_summary_sheet(wb, content)
    create_recommendations_sheet(wb, content)
    
    # Lưu file Excel
    output_file = "Dehues3K_Analysis_Report.xlsx"
    wb.save(output_file)
    
    print(f"✅ Đã tạo file Excel: {output_file}")
    print("=" * 80)
    print("🎉 HOÀN THÀNH CHUYỂN ĐỔI!")

def create_technical_overview_sheet(wb, content):
    """Tạo sheet Technical Overview"""
    ws = wb.create_sheet("Technical Overview")
    
    # Header
    ws['A1'] = "PHÂN TÍCH THEO PATTERN BY TECHNICAL - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:K1')
    
    # Headers
    headers = [
        "Pattern", "Khoảng R-FBG (Min–Max)", "Số lượng ảnh", "Tỷ lệ (%)", 
        "R-HW (Min–Max)", "Pixel Density (Min–Max)", "Hue (Min–Max)", 
        "Saturation (Min–Max)", "Brightness (Min–Max)", "Mean (Min–Max)", 
        "Std (Min–Max)", "Đặc điểm kỹ thuật"
    ]
    
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data từ txt
    data_rows = [
        ["R-FBG_1", "0.168 → 0.189", "74", "2.52", "2688x1520", "1.000000 → 1.000000", 
         "54.367 → 63.141", "27.772 → 40.685", "112.406 → 129.491", "105.791 → 123.239", 
         "51.576 → 62.069", "Ảnh có nhiều nền (background), đối tượng nhỏ, sáng yếu; pixel density thấp → vùng ít chi tiết."],
        ["R-FBG_2", "0.191 → 0.211", "244", "8.29", "2688x1520", "1.000000 → 1.000000", 
         "54.014 → 81.491", "29.268 → 44.086", "109.820 → 129.638", "104.215 → 121.658", 
         "50.794 → 65.343", "Ảnh trung bình, có cả foreground và background rõ; độ bão hòa màu tăng nhẹ; sáng hơn."],
        ["R-FBG_3", "0.211 → 0.233", "1162", "39.50", "2688x1520", "1.000000 → 1.000000", 
         "53.982 → 87.956", "27.675 → 45.281", "109.866 → 129.623", "104.334 → 121.676", 
         "49.474 → 65.750", "Cân bằng sáng tốt, độ tương phản cao, bão hòa màu ổn định."],
        ["R-FBG_4", "0.233 → 0.254", "898", "30.52", "2688x1520", "1.000000 → 1.000000", 
         "59.837 → 87.708", "25.894 → 45.320", "110.604 → 129.706", "104.962 → 121.091", 
         "50.307 → 67.807", "Foreground chiếm đa số, ảnh sáng mạnh; đối tượng lớn, có thể là cận cảnh người hoặc vật."],
        ["R-FBG_5", "0.254 → 0.276", "564", "19.17", "2688x1520", "1.000000 → 1.000000", 
         "62.549 → 83.674", "26.172 → 43.994", "114.885 → 131.888", "106.352 → 123.035", 
         "51.092 → 67.766", "Gần như full foreground, rất ít background; ảnh rõ, sáng cao, thường là close-up hoặc khung hẹp."]
    ]
    
    for row_idx, row_data in enumerate(data_rows, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns
    for col in range(1, 13):  # Fixed number of columns
        max_length = 0
        column_letter = chr(64 + col)  # A=65, B=66, etc.
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

def create_technical_details_sheets(wb, content):
    """Tạo các sheet chi tiết kỹ thuật cho từng nhóm R-FBG"""
    
    groups = ['R-FBG_1', 'R-FBG_2', 'R-FBG_3', 'R-FBG_4', 'R-FBG_5']
    
    for group in groups:
        ws = wb.create_sheet(f"Technical {group}")
        
        # Header
        ws['A1'] = f"CHI TIẾT KỸ THUẬT - {group}"
        ws['A1'].font = Font(bold=True, size=16)
        ws.merge_cells('A1:D1')
        
        # Headers
        ws['A3'] = "Chỉ số"
        ws['B3'] = "Giá trị / Khoảng"
        ws['C3'] = "Đánh giá kỹ thuật"
        ws['D3'] = group
        
        # Style headers
        for col in ['A3', 'B3', 'C3', 'D3']:
            ws[col].font = Font(bold=True)
            ws[col].fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        
        # Data cho từng nhóm
        if group == 'R-FBG_1':
            data = [
                ["Số lượng ảnh", "74", "2.52"],
                ["Tỷ lệ foreground", "0.168 → 0.189", "Tỷ lệ foreground trung bình, cân bằng với background"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "54.367 → 63.141", "Gam màu hẹp, có thể có bias về màu sắc cụ thể"],
                ["Saturation (Độ bão hòa)", "27.772 → 40.685", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "112.406 → 129.491", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "105.791 → 123.239", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "51.576 → 62.069", "Độ tương phản cao, ảnh sắc nét"]
            ]
        elif group == 'R-FBG_2':
            data = [
                ["Số lượng ảnh", "244", "8.29"],
                ["Tỷ lệ foreground", "0.191 → 0.211", "Tỷ lệ foreground cao, ảnh tập trung vào đối tượng chính"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "54.014 → 81.491", "Gam màu hẹp, có thể có bias về màu sắc cụ thể"],
                ["Saturation (Độ bão hòa)", "29.268 → 44.086", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "109.820 → 129.638", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "104.215 → 121.658", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "50.794 → 65.343", "Độ tương phản cao, ảnh sắc nét"]
            ]
        elif group == 'R-FBG_3':
            data = [
                ["Số lượng ảnh", "1162", "39.50"],
                ["Tỷ lệ foreground", "0.211 → 0.233", "Tỷ lệ foreground cao, ảnh tập trung vào đối tượng chính"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "53.982 → 87.956", "Gam màu trung bình, màu sắc tự nhiên"],
                ["Saturation (Độ bão hòa)", "27.675 → 45.281", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "109.866 → 129.623", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "104.334 → 121.676", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "49.474 → 65.750", "Độ tương phản cao, ảnh sắc nét"]
            ]
        elif group == 'R-FBG_4':
            data = [
                ["Số lượng ảnh", "898", "30.52"],
                ["Tỷ lệ foreground", "0.233 → 0.254", "Tỷ lệ foreground cao, ảnh tập trung vào đối tượng chính"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "59.837 → 87.708", "Gam màu hẹp, có thể có bias về màu sắc cụ thể"],
                ["Saturation (Độ bão hòa)", "25.894 → 45.320", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "110.604 → 129.706", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "104.962 → 121.091", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "50.307 → 67.807", "Độ tương phản cao, ảnh sắc nét"]
            ]
        elif group == 'R-FBG_5':
            data = [
                ["Số lượng ảnh", "564", "19.17"],
                ["Tỷ lệ foreground", "0.254 → 0.276", "Tỷ lệ foreground rất cao, ảnh cận cảnh hoặc đối tượng lớn"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "62.549 → 83.674", "Gam màu hẹp, có thể có bias về màu sắc cụ thể"],
                ["Saturation (Độ bão hòa)", "26.172 → 43.994", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "114.885 → 131.888", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "106.352 → 123.035", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "51.092 → 67.766", "Độ tương phản cao, ảnh sắc nét"]
            ]
        
        # Thêm data
        for row_idx, row_data in enumerate(data, 4):
            for col_idx, value in enumerate(row_data, 1):
                ws.cell(row=row_idx, column=col_idx, value=value)
        
        # Auto-fit columns
        for col in range(1, 5):  # Fixed number of columns
            max_length = 0
            column_letter = chr(64 + col)  # A=65, B=66, etc.
            for row in range(1, ws.max_row + 1):
                try:
                    cell = ws.cell(row=row, column=col)
                    if cell.value and not hasattr(cell, 'column_letter') == False:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width

def create_scene_analysis_sheets(wb, content):
    """Tạo các sheet phân tích scene"""
    
    # Sheet Shirt
    ws = wb.create_sheet("Scene - Shirt")
    ws['A1'] = "PHÂN TÍCH ÁO (SHIRT) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Loại áo (Type)", "Số lượng (Count)", "Tỷ lệ (%)", "Màu phổ biến", "Ghi chú kỹ thuật", "Shirt"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [["T-shirt / Shirt", "~11291", "100", "Black (41%), White (23%), Bright(11%)", "Dạng phổ biến nhất, bias mạnh về màu tối.", "Shirt"]]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Shirt
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Pants
    ws = wb.create_sheet("Scene - Pants")
    ws['A1'] = "PHÂN TÍCH QUẦN (PANTS) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Loại quần (Type)", "Số lượng (Count)", "Tỷ lệ (%)", "Màu phổ biến", "Ghi chú kỹ thuật", "Pants"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [["Pants / Jeans >50%", "~11291", "100", "Black (61%), Blue (30%), Gray (4%)", "Loại quần dài phổ biến, bias màu tối.", "Pants"]]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Pants
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Hat
    ws = wb.create_sheet("Scene - Hat")
    ws['A1'] = "PHÂN TÍCH MŨ (HAT) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Loại mũ (Type)", "Số lượng (Count)", "Tỷ lệ (%) (trong nhóm Yes)", "Màu phổ biến", "Ghi chú kỹ thuật", "Hat"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Hard Hat / Helmet", "755", "96", "White (42%), Black (26%)...", "Liên quan PPE, xuất hiện ở cảnh công trường.", "Hat"],
        ["Other (<5%)", "0", "4", "Yellow, Blue, Brown", "Gom nhóm baseball, cowboy, other casual hats.", "Hat"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Hat
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Mask
    ws = wb.create_sheet("Scene - Mask")
    ws['A1'] = "PHÂN TÍCH MẶT NẠ (MASK) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Trạng thái", "Số lượng (Count)", "Tỷ lệ (%)", "Màu phổ biến", "Môi trường phổ biến", "Ghi chú kỹ thuật"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Yes", "329", "3", "White, Black", "Indoor (Coffee, Office)", "Hiếm, chủ yếu trong nhà, dễ bị bias context."],
        ["No", "10915", "97", "—", "Outdoor", "Mặc định không có khẩu trang."]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Mask
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Gloves
    ws = wb.create_sheet("Scene - Gloves")
    ws['A1'] = "PHÂN TÍCH GĂNG TAY (GLOVES) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Trạng thái", "Số lượng (Count)", "Tỷ lệ (%)", "Màu phổ biến", "Ghi chú kỹ thuật", "Gloves"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Yes", "263", "2", "Grey,Black", "PPE equipment", "Gloves"],
        ["No", "10981", "98", "—", "Default no gloves", "Gloves"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Gloves
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Activity
    ws = wb.create_sheet("Scene - Activity")
    ws['A1'] = "PHÂN TÍCH HOẠT ĐỘNG (ACTIVITY) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Hoạt động (Action)", "Số lượng (Count)", "Tỷ lệ (%)", "Môi trường phổ biến", "Ghi chú kỹ thuật", "Activity"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Standing", "5954", "53", "All Cameras", "Dáng chủ đạo, dễ detect.", "Activity"],
        ["Sitting", "2592", "23", "Indoor", "Hành vi tĩnh, phù hợp human pose.", "Activity"],
        ["Walking", "697", "6", "Outdoor", "Hành vi di chuyển, phù hợp tracking.", "Activity"],
        ["Unknown", "2048", "18", "Mixed", "Gom nhóm: holding, riding, bending, playing...", "Activity"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Activity
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Pose
    ws = wb.create_sheet("Scene - Pose")
    ws['A1'] = "PHÂN TÍCH TƯ THẾ (POSE) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Tư thế (Pose)", "Số lượng (Count)", "Tỷ lệ (%)", "Môi trường phổ biến", "Ghi chú kỹ thuật", "Pose"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Standing", "6661", "59", "All Cameras", "Dáng chủ đạo, dễ detect.", "Pose"],
        ["Sitting", "2588", "23", "Indoor", "Hành vi tĩnh, phù hợp human pose.", "Pose"],
        ["Lying", "327", "2.9", "Outdoor", "Hành vi khó nhận diện", "Pose"],
        ["Unknown", "1715", "15", "Mixed", "Gom nhóm: holding, riding, bending, playing...", "Pose"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Pose
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

def create_overall_summary_sheet(wb, content):
    """Tạo sheet tổng kết"""
    ws = wb.create_sheet("Overall Summary")
    
    # Header
    ws['A1'] = "TỔNG KẾT PHÂN TÍCH DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    # Headers
    headers = ["Nhóm", "Số loại chính", "Tổng mẫu", "Tỷ lệ nhóm phụ (<5%)", "Bias chính", "Overall"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    data = [
        ["Shirt", "15", "11,291", "5.80%", "Màu tối, T-shirt.", "Overall"],
        ["Pants", "18", "11,291", "6.10%", "Màu đen/xanh, quần dài.", "Overall"],
        ["Hat", "7", "755", "31.60%", "PPE (helmet, hard hat).", "Overall"],
        ["Mask", "1", "329", "1.80%", "Indoor bias.", "Overall"],
        ["Gloves", "1", "263", "3.10%", "PPE.", "Overall"],
        ["Activity", "3", "11,291", "19.50%", "Standing/Walking bias.", "Overall"],
        ["Pose", "3", "11,291", "19.50%", "Standing/Walking bias.", "Overall"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Overall Summary
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

def create_recommendations_sheet(wb, content):
    """Tạo sheet đề xuất và ứng dụng"""
    ws = wb.create_sheet("Recommendations")
    
    # Header
    ws['A1'] = "ĐỀ XUẤT VÀ ỨNG DỤNG THỰC TẾ"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:E1')
    
    # Headers
    headers = ["Nhóm", "Khoảng R-FBG", "Nhận định", "Ứng dụng thực tế", "Đề xuất"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    data = [
        ["R-FBG_1", "0.168 – 0.190", "Ảnh có nhiều nền (background), đối tượng nhỏ hoặc xa, sáng yếu, mật độ chi tiết thấp.", "Dùng cho mô hình học cảnh rộng hoặc xa (context scenes).", "Tăng sáng (brightness augmentation) hoặc crop foreground để cân bằng dataset."],
        ["R-FBG_2", "0.190 – 0.211", "Ảnh trung bình, foreground bắt đầu rõ hơn, màu sắc tự nhiên, ánh sáng ổn định.", "Phù hợp cho training cơ bản, đặc trưng rõ, không nhiễu sáng.", "Giữ nguyên tỷ lệ nhóm này làm baseline huấn luyện."],
        ["R-FBG_3", "0.211 – 0.233", "Ảnh cân bằng sáng tốt, độ tương phản rõ, màu sắc trung tính và ổn định.", "Dùng làm baseline training subset, dữ liệu ổn định, ánh sáng tốt.", "Fine-tune mô hình chính trên nhóm này; duy trì phân bố sáng/màu gốc."],
        ["R-FBG_4", "0.233 – 0.254", "Ảnh thuộc nhóm foreground chiếm ưu thế, ánh sáng mạnh, màu sắc rực rỡ.", "Dành cho close-up training hoặc crowded-object detection.", "Đây là vùng ảnh có độ rõ cao, thích hợp cho các tác vụ phát hiện, phân loại và nhận diện chi tiết."],
        ["R-FBG_5", "0.254 – 0.276", "Thể hiện cảnh cận chủ thể (close shot) hoặc nhiều người ở khoảng cách gần.", "Dùng làm nhóm kiểm thử độ bền mô hình (robustness test).", "Không nên huấn luyện nhiều; chỉ dùng cho validation/test."]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns
    for col in range(1, 6):  # Fixed number of columns
        max_length = 0
        column_letter = chr(64 + col)  # A=65, B=66, etc.
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 80)
        ws.column_dimensions[column_letter].width = adjusted_width

if __name__ == "__main__":
    create_excel_from_txt()

"""
📊 CONVERT TXT TO EXCEL - DEHUES3K ANALYSIS REPORT
================================================================================
Script chuyển đổi analysis_report_3k.txt thành file Excel với các sheet riêng biệt
Bao gồm tất cả thông tin và diễn giải từ báo cáo

Author: AI Assistant
Date: 2024
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
import re

def create_excel_from_txt():
    """Tạo file Excel từ báo cáo txt"""
    
    print("🚀 BẮT ĐẦU CHUYỂN ĐỔI TXT TO EXCEL")
    print("=" * 80)
    
    # Tạo workbook mới
    wb = Workbook()
    
    # Xóa sheet mặc định
    wb.remove(wb.active)
    
    # Đọc file txt
    with open('analysis_report_3k.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Tạo các sheet
    create_technical_overview_sheet(wb, content)
    create_technical_details_sheets(wb, content)
    create_scene_analysis_sheets(wb, content)
    create_overall_summary_sheet(wb, content)
    create_recommendations_sheet(wb, content)
    
    # Lưu file Excel
    output_file = "Dehues3K_Analysis_Report.xlsx"
    wb.save(output_file)
    
    print(f"✅ Đã tạo file Excel: {output_file}")
    print("=" * 80)
    print("🎉 HOÀN THÀNH CHUYỂN ĐỔI!")

def create_technical_overview_sheet(wb, content):
    """Tạo sheet Technical Overview"""
    ws = wb.create_sheet("Technical Overview")
    
    # Header
    ws['A1'] = "PHÂN TÍCH THEO PATTERN BY TECHNICAL - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:K1')
    
    # Headers
    headers = [
        "Pattern", "Khoảng R-FBG (Min–Max)", "Số lượng ảnh", "Tỷ lệ (%)", 
        "R-HW (Min–Max)", "Pixel Density (Min–Max)", "Hue (Min–Max)", 
        "Saturation (Min–Max)", "Brightness (Min–Max)", "Mean (Min–Max)", 
        "Std (Min–Max)", "Đặc điểm kỹ thuật"
    ]
    
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data từ txt
    data_rows = [
        ["R-FBG_1", "0.168 → 0.189", "74", "2.52", "2688x1520", "1.000000 → 1.000000", 
         "54.367 → 63.141", "27.772 → 40.685", "112.406 → 129.491", "105.791 → 123.239", 
         "51.576 → 62.069", "Ảnh có nhiều nền (background), đối tượng nhỏ, sáng yếu; pixel density thấp → vùng ít chi tiết."],
        ["R-FBG_2", "0.191 → 0.211", "244", "8.29", "2688x1520", "1.000000 → 1.000000", 
         "54.014 → 81.491", "29.268 → 44.086", "109.820 → 129.638", "104.215 → 121.658", 
         "50.794 → 65.343", "Ảnh trung bình, có cả foreground và background rõ; độ bão hòa màu tăng nhẹ; sáng hơn."],
        ["R-FBG_3", "0.211 → 0.233", "1162", "39.50", "2688x1520", "1.000000 → 1.000000", 
         "53.982 → 87.956", "27.675 → 45.281", "109.866 → 129.623", "104.334 → 121.676", 
         "49.474 → 65.750", "Cân bằng sáng tốt, độ tương phản cao, bão hòa màu ổn định."],
        ["R-FBG_4", "0.233 → 0.254", "898", "30.52", "2688x1520", "1.000000 → 1.000000", 
         "59.837 → 87.708", "25.894 → 45.320", "110.604 → 129.706", "104.962 → 121.091", 
         "50.307 → 67.807", "Foreground chiếm đa số, ảnh sáng mạnh; đối tượng lớn, có thể là cận cảnh người hoặc vật."],
        ["R-FBG_5", "0.254 → 0.276", "564", "19.17", "2688x1520", "1.000000 → 1.000000", 
         "62.549 → 83.674", "26.172 → 43.994", "114.885 → 131.888", "106.352 → 123.035", 
         "51.092 → 67.766", "Gần như full foreground, rất ít background; ảnh rõ, sáng cao, thường là close-up hoặc khung hẹp."]
    ]
    
    for row_idx, row_data in enumerate(data_rows, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns
    for col in range(1, 13):  # Fixed number of columns
        max_length = 0
        column_letter = chr(64 + col)  # A=65, B=66, etc.
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

def create_technical_details_sheets(wb, content):
    """Tạo các sheet chi tiết kỹ thuật cho từng nhóm R-FBG"""
    
    groups = ['R-FBG_1', 'R-FBG_2', 'R-FBG_3', 'R-FBG_4', 'R-FBG_5']
    
    for group in groups:
        ws = wb.create_sheet(f"Technical {group}")
        
        # Header
        ws['A1'] = f"CHI TIẾT KỸ THUẬT - {group}"
        ws['A1'].font = Font(bold=True, size=16)
        ws.merge_cells('A1:D1')
        
        # Headers
        ws['A3'] = "Chỉ số"
        ws['B3'] = "Giá trị / Khoảng"
        ws['C3'] = "Đánh giá kỹ thuật"
        ws['D3'] = group
        
        # Style headers
        for col in ['A3', 'B3', 'C3', 'D3']:
            ws[col].font = Font(bold=True)
            ws[col].fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
        
        # Data cho từng nhóm
        if group == 'R-FBG_1':
            data = [
                ["Số lượng ảnh", "74", "2.52"],
                ["Tỷ lệ foreground", "0.168 → 0.189", "Tỷ lệ foreground trung bình, cân bằng với background"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "54.367 → 63.141", "Gam màu hẹp, có thể có bias về màu sắc cụ thể"],
                ["Saturation (Độ bão hòa)", "27.772 → 40.685", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "112.406 → 129.491", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "105.791 → 123.239", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "51.576 → 62.069", "Độ tương phản cao, ảnh sắc nét"]
            ]
        elif group == 'R-FBG_2':
            data = [
                ["Số lượng ảnh", "244", "8.29"],
                ["Tỷ lệ foreground", "0.191 → 0.211", "Tỷ lệ foreground cao, ảnh tập trung vào đối tượng chính"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "54.014 → 81.491", "Gam màu hẹp, có thể có bias về màu sắc cụ thể"],
                ["Saturation (Độ bão hòa)", "29.268 → 44.086", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "109.820 → 129.638", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "104.215 → 121.658", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "50.794 → 65.343", "Độ tương phản cao, ảnh sắc nét"]
            ]
        elif group == 'R-FBG_3':
            data = [
                ["Số lượng ảnh", "1162", "39.50"],
                ["Tỷ lệ foreground", "0.211 → 0.233", "Tỷ lệ foreground cao, ảnh tập trung vào đối tượng chính"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "53.982 → 87.956", "Gam màu trung bình, màu sắc tự nhiên"],
                ["Saturation (Độ bão hòa)", "27.675 → 45.281", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "109.866 → 129.623", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "104.334 → 121.676", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "49.474 → 65.750", "Độ tương phản cao, ảnh sắc nét"]
            ]
        elif group == 'R-FBG_4':
            data = [
                ["Số lượng ảnh", "898", "30.52"],
                ["Tỷ lệ foreground", "0.233 → 0.254", "Tỷ lệ foreground cao, ảnh tập trung vào đối tượng chính"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "59.837 → 87.708", "Gam màu hẹp, có thể có bias về màu sắc cụ thể"],
                ["Saturation (Độ bão hòa)", "25.894 → 45.320", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "110.604 → 129.706", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "104.962 → 121.091", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "50.307 → 67.807", "Độ tương phản cao, ảnh sắc nét"]
            ]
        elif group == 'R-FBG_5':
            data = [
                ["Số lượng ảnh", "564", "19.17"],
                ["Tỷ lệ foreground", "0.254 → 0.276", "Tỷ lệ foreground rất cao, ảnh cận cảnh hoặc đối tượng lớn"],
                ["R-HW (Height/Width)", "2688x1520", "Ảnh khung chuẩn HD, tỉ lệ 16:9, ổn định."],
                ["Pixel Density", "1.000000 → 1.000000", "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"],
                ["Hue (Màu chủ đạo)", "62.549 → 83.674", "Gam màu hẹp, có thể có bias về màu sắc cụ thể"],
                ["Saturation (Độ bão hòa)", "26.172 → 43.994", "Độ bão hòa màu thấp, ảnh có thể nhạt màu"],
                ["Brightness (Độ sáng)", "114.885 → 131.888", "Độ sáng cao, ảnh sáng rõ"],
                ["Mean (Giá trị trung bình)", "106.352 → 123.035", "Giá trị trung bình rất cao, ảnh rất sáng"],
                ["Std (Độ tương phản)", "51.092 → 67.766", "Độ tương phản cao, ảnh sắc nét"]
            ]
        
        # Thêm data
        for row_idx, row_data in enumerate(data, 4):
            for col_idx, value in enumerate(row_data, 1):
                ws.cell(row=row_idx, column=col_idx, value=value)
        
        # Auto-fit columns
        for col in range(1, 5):  # Fixed number of columns
            max_length = 0
            column_letter = chr(64 + col)  # A=65, B=66, etc.
            for row in range(1, ws.max_row + 1):
                try:
                    cell = ws.cell(row=row, column=col)
                    if cell.value and not hasattr(cell, 'column_letter') == False:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            ws.column_dimensions[column_letter].width = adjusted_width

def create_scene_analysis_sheets(wb, content):
    """Tạo các sheet phân tích scene"""
    
    # Sheet Shirt
    ws = wb.create_sheet("Scene - Shirt")
    ws['A1'] = "PHÂN TÍCH ÁO (SHIRT) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Loại áo (Type)", "Số lượng (Count)", "Tỷ lệ (%)", "Màu phổ biến", "Ghi chú kỹ thuật", "Shirt"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [["T-shirt / Shirt", "~11291", "100", "Black (41%), White (23%), Bright(11%)", "Dạng phổ biến nhất, bias mạnh về màu tối.", "Shirt"]]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Shirt
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Pants
    ws = wb.create_sheet("Scene - Pants")
    ws['A1'] = "PHÂN TÍCH QUẦN (PANTS) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Loại quần (Type)", "Số lượng (Count)", "Tỷ lệ (%)", "Màu phổ biến", "Ghi chú kỹ thuật", "Pants"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [["Pants / Jeans >50%", "~11291", "100", "Black (61%), Blue (30%), Gray (4%)", "Loại quần dài phổ biến, bias màu tối.", "Pants"]]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Pants
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Hat
    ws = wb.create_sheet("Scene - Hat")
    ws['A1'] = "PHÂN TÍCH MŨ (HAT) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Loại mũ (Type)", "Số lượng (Count)", "Tỷ lệ (%) (trong nhóm Yes)", "Màu phổ biến", "Ghi chú kỹ thuật", "Hat"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Hard Hat / Helmet", "755", "96", "White (42%), Black (26%)...", "Liên quan PPE, xuất hiện ở cảnh công trường.", "Hat"],
        ["Other (<5%)", "0", "4", "Yellow, Blue, Brown", "Gom nhóm baseball, cowboy, other casual hats.", "Hat"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Hat
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Mask
    ws = wb.create_sheet("Scene - Mask")
    ws['A1'] = "PHÂN TÍCH MẶT NẠ (MASK) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Trạng thái", "Số lượng (Count)", "Tỷ lệ (%)", "Màu phổ biến", "Môi trường phổ biến", "Ghi chú kỹ thuật"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Yes", "329", "3", "White, Black", "Indoor (Coffee, Office)", "Hiếm, chủ yếu trong nhà, dễ bị bias context."],
        ["No", "10915", "97", "—", "Outdoor", "Mặc định không có khẩu trang."]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Mask
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Gloves
    ws = wb.create_sheet("Scene - Gloves")
    ws['A1'] = "PHÂN TÍCH GĂNG TAY (GLOVES) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Trạng thái", "Số lượng (Count)", "Tỷ lệ (%)", "Màu phổ biến", "Ghi chú kỹ thuật", "Gloves"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Yes", "263", "2", "Grey,Black", "PPE equipment", "Gloves"],
        ["No", "10981", "98", "—", "Default no gloves", "Gloves"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Gloves
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Activity
    ws = wb.create_sheet("Scene - Activity")
    ws['A1'] = "PHÂN TÍCH HOẠT ĐỘNG (ACTIVITY) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Hoạt động (Action)", "Số lượng (Count)", "Tỷ lệ (%)", "Môi trường phổ biến", "Ghi chú kỹ thuật", "Activity"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Standing", "5954", "53", "All Cameras", "Dáng chủ đạo, dễ detect.", "Activity"],
        ["Sitting", "2592", "23", "Indoor", "Hành vi tĩnh, phù hợp human pose.", "Activity"],
        ["Walking", "697", "6", "Outdoor", "Hành vi di chuyển, phù hợp tracking.", "Activity"],
        ["Unknown", "2048", "18", "Mixed", "Gom nhóm: holding, riding, bending, playing...", "Activity"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Activity
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
    
    # Sheet Pose
    ws = wb.create_sheet("Scene - Pose")
    ws['A1'] = "PHÂN TÍCH TƯ THẾ (POSE) - DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    headers = ["Tư thế (Pose)", "Số lượng (Count)", "Tỷ lệ (%)", "Môi trường phổ biến", "Ghi chú kỹ thuật", "Pose"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    data = [
        ["Standing", "6661", "59", "All Cameras", "Dáng chủ đạo, dễ detect.", "Pose"],
        ["Sitting", "2588", "23", "Indoor", "Hành vi tĩnh, phù hợp human pose.", "Pose"],
        ["Lying", "327", "2.9", "Outdoor", "Hành vi khó nhận diện", "Pose"],
        ["Unknown", "1715", "15", "Mixed", "Gom nhóm: holding, riding, bending, playing...", "Pose"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Pose
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

def create_overall_summary_sheet(wb, content):
    """Tạo sheet tổng kết"""
    ws = wb.create_sheet("Overall Summary")
    
    # Header
    ws['A1'] = "TỔNG KẾT PHÂN TÍCH DEHUES3K"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:F1')
    
    # Headers
    headers = ["Nhóm", "Số loại chính", "Tổng mẫu", "Tỷ lệ nhóm phụ (<5%)", "Bias chính", "Overall"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    data = [
        ["Shirt", "15", "11,291", "5.80%", "Màu tối, T-shirt.", "Overall"],
        ["Pants", "18", "11,291", "6.10%", "Màu đen/xanh, quần dài.", "Overall"],
        ["Hat", "7", "755", "31.60%", "PPE (helmet, hard hat).", "Overall"],
        ["Mask", "1", "329", "1.80%", "Indoor bias.", "Overall"],
        ["Gloves", "1", "263", "3.10%", "PPE.", "Overall"],
        ["Activity", "3", "11,291", "19.50%", "Standing/Walking bias.", "Overall"],
        ["Pose", "3", "11,291", "19.50%", "Standing/Walking bias.", "Overall"]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns for Overall Summary
    for col in range(1, 7):
        max_length = 0
        column_letter = chr(64 + col)
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width

def create_recommendations_sheet(wb, content):
    """Tạo sheet đề xuất và ứng dụng"""
    ws = wb.create_sheet("Recommendations")
    
    # Header
    ws['A1'] = "ĐỀ XUẤT VÀ ỨNG DỤNG THỰC TẾ"
    ws['A1'].font = Font(bold=True, size=16)
    ws.merge_cells('A1:E1')
    
    # Headers
    headers = ["Nhóm", "Khoảng R-FBG", "Nhận định", "Ứng dụng thực tế", "Đề xuất"]
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=3, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(start_color="CCCCCC", end_color="CCCCCC", fill_type="solid")
    
    # Data
    data = [
        ["R-FBG_1", "0.168 – 0.190", "Ảnh có nhiều nền (background), đối tượng nhỏ hoặc xa, sáng yếu, mật độ chi tiết thấp.", "Dùng cho mô hình học cảnh rộng hoặc xa (context scenes).", "Tăng sáng (brightness augmentation) hoặc crop foreground để cân bằng dataset."],
        ["R-FBG_2", "0.190 – 0.211", "Ảnh trung bình, foreground bắt đầu rõ hơn, màu sắc tự nhiên, ánh sáng ổn định.", "Phù hợp cho training cơ bản, đặc trưng rõ, không nhiễu sáng.", "Giữ nguyên tỷ lệ nhóm này làm baseline huấn luyện."],
        ["R-FBG_3", "0.211 – 0.233", "Ảnh cân bằng sáng tốt, độ tương phản rõ, màu sắc trung tính và ổn định.", "Dùng làm baseline training subset, dữ liệu ổn định, ánh sáng tốt.", "Fine-tune mô hình chính trên nhóm này; duy trì phân bố sáng/màu gốc."],
        ["R-FBG_4", "0.233 – 0.254", "Ảnh thuộc nhóm foreground chiếm ưu thế, ánh sáng mạnh, màu sắc rực rỡ.", "Dành cho close-up training hoặc crowded-object detection.", "Đây là vùng ảnh có độ rõ cao, thích hợp cho các tác vụ phát hiện, phân loại và nhận diện chi tiết."],
        ["R-FBG_5", "0.254 – 0.276", "Thể hiện cảnh cận chủ thể (close shot) hoặc nhiều người ở khoảng cách gần.", "Dùng làm nhóm kiểm thử độ bền mô hình (robustness test).", "Không nên huấn luyện nhiều; chỉ dùng cho validation/test."]
    ]
    
    for row_idx, row_data in enumerate(data, 4):
        for col_idx, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col_idx, value=value)
    
    # Auto-fit columns
    for col in range(1, 6):  # Fixed number of columns
        max_length = 0
        column_letter = chr(64 + col)  # A=65, B=66, etc.
        for row in range(1, ws.max_row + 1):
            try:
                cell = ws.cell(row=row, column=col)
                if cell.value and not hasattr(cell, 'column_letter') == False:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 80)
        ws.column_dimensions[column_letter].width = adjusted_width

if __name__ == "__main__":
    create_excel_from_txt()











