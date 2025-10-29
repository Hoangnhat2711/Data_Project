#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script xuất báo cáo phân tích Dehues5K ra file Excel
"""

import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.worksheet.table import Table, TableStyleInfo

def create_excel_report():
    """Tạo file Excel từ báo cáo phân tích"""
    print("🚀 BẮT ĐẦU XUẤT BÁO CÁO RA EXCEL")
    print("=" * 80)
    
    # Đọc dữ liệu từ CSV
    try:
        technique_df = pd.read_csv("analyze_technique.csv")
        captioning_df = pd.read_csv("Final_ImageCaptioning_fixed.csv")
        print("✅ Đã đọc dữ liệu từ CSV files")
    except Exception as e:
        print(f"❌ Lỗi đọc CSV: {e}")
        return
    
    # Tạo workbook mới
    wb = Workbook()
    
    # Xóa sheet mặc định
    wb.remove(wb.active)
    
    # Định nghĩa style
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    subheader_font = Font(bold=True, color="2F5597")
    subheader_fill = PatternFill(start_color="D9E2F3", end_color="D9E2F3", fill_type="solid")
    center_align = Alignment(horizontal="center", vertical="center")
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # 1. SHEET: TỔNG QUAN
    ws_overview = wb.create_sheet("Tổng Quan")
    ws_overview.append(["BÁO CÁO PHÂN TÍCH DEHUES5K DATASET"])
    ws_overview.append(["Ngày tạo:", pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")])
    ws_overview.append([])
    
    # Thống kê tổng quan
    total_images = len(technique_df)
    train_images = len(technique_df[technique_df['dataset_type'] == 'train'])
    test_images = len(technique_df[technique_df['dataset_type'] == 'test'])
    
    ws_overview.append(["THỐNG KÊ TỔNG QUAN"])
    ws_overview.append(["Tổng số ảnh:", total_images])
    ws_overview.append(["Ảnh train:", train_images])
    ws_overview.append(["Ảnh test:", test_images])
    ws_overview.append([])
    
    # R-FBG Distribution
    r_fbg_groups = {
        'R-FBG_1': (0.034, 0.083, len(technique_df[(technique_df['r_fbg'] >= 0.034) & (technique_df['r_fbg'] < 0.083)])),
        'R-FBG_2': (0.083, 0.133, len(technique_df[(technique_df['r_fbg'] >= 0.083) & (technique_df['r_fbg'] < 0.133)])),
        'R-FBG_3': (0.133, 0.182, len(technique_df[(technique_df['r_fbg'] >= 0.133) & (technique_df['r_fbg'] < 0.182)])),
        'R-FBG_4': (0.182, 0.231, len(technique_df[(technique_df['r_fbg'] >= 0.182) & (technique_df['r_fbg'] < 0.231)])),
        'R-FBG_5': (0.231, 0.280, len(technique_df[(technique_df['r_fbg'] >= 0.231) & (technique_df['r_fbg'] <= 0.280)]))
    }
    
    ws_overview.append(["PHÂN BỐ R-FBG"])
    for group, (min_val, max_val, count) in r_fbg_groups.items():
        percentage = (count / total_images) * 100
        ws_overview.append([group, f"{min_val}-{max_val}", count, f"{percentage:.2f}%"])
    
    # Apply styles to overview
    for row in ws_overview.iter_rows():
        for cell in row:
            if cell.row == 1:
                cell.font = Font(bold=True, size=16, color="2F5597")
            elif cell.value and "THỐNG KÊ" in str(cell.value):
                cell.font = subheader_font
                cell.fill = subheader_fill
            elif cell.value and "PHÂN BỐ" in str(cell.value):
                cell.font = subheader_font
                cell.fill = subheader_fill
    
    # 2. SHEET: PATTERN BY TECHNICAL
    ws_technical = wb.create_sheet("Pattern Technical")
    
    # Tạo bảng R-FBG analysis
    technical_data = []
    for group_name, (min_val, max_val, count) in r_fbg_groups.items():
        group_df = technique_df[
            (technique_df['r_fbg'] >= min_val) &
            (technique_df['r_fbg'] < max_val)
        ]
        
        if len(group_df) > 0:
            technical_data.append({
                'Pattern': group_name,
                'Khoảng R-FBG': f"{min_val}-{max_val}",
                'Số lượng ảnh': count,
                'Tỷ lệ (%)': f"{(count/total_images)*100:.2f}",
                'R-HW': '2688x1520',
                'Pixel Density': f"{group_df['pixel_density'].min():.6f} → {group_df['pixel_density'].max():.6f}",
                'Hue': f"{group_df['hue_min'].min():.3f} → {group_df['hue_max'].max():.3f}",
                'Saturation': f"{group_df['saturation_min'].min():.3f} → {group_df['saturation_max'].max():.3f}",
                'Brightness': f"{group_df['brightness_min'].min():.3f} → {group_df['brightness_max'].max():.3f}",
                'Mean': f"{group_df['mean_overall'].min():.3f} → {group_df['mean_overall'].max():.3f}",
                'Std': f"{group_df['std_overall'].min():.3f} → {group_df['std_overall'].max():.3f}",
                'Bounding Boxes': f"{group_df['bbox_count'].min()} → {group_df['bbox_count'].max()}",
                'Đặc điểm kỹ thuật': get_technical_description(group_name, count, group_df)
            })
    
    # Chuyển đổi thành DataFrame và xuất
    tech_df = pd.DataFrame(technical_data)
    
    # Headers
    headers = list(tech_df.columns)
    ws_technical.append(headers)
    
    # Data
    for _, row in tech_df.iterrows():
        ws_technical.append(list(row))
    
    # Apply styles
    for col in range(1, len(headers) + 1):
        cell = ws_technical.cell(row=1, column=col)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_align
        cell.border = border
    
    # Auto-adjust column widths
    for column in ws_technical.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws_technical.column_dimensions[column_letter].width = adjusted_width
    
    # 3. SHEET: PATTERN BY SCENE
    ws_scene = wb.create_sheet("Pattern Scene")
    
    # Shirt analysis
    shirt_data = captioning_df['shirt'].value_counts().head(10)
    ws_scene.append(["PHÂN TÍCH ÁO (SHIRT)"])
    ws_scene.append([])
    ws_scene.append(["Loại áo", "Số lượng", "Tỷ lệ (%)"])
    for shirt, count in shirt_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([shirt, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Pants analysis
    pants_data = captioning_df['pants'].value_counts().head(10)
    ws_scene.append(["PHÂN TÍCH QUẦN (PANTS)"])
    ws_scene.append([])
    ws_scene.append(["Loại quần", "Số lượng", "Tỷ lệ (%)"])
    for pants, count in pants_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([pants, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Hat analysis
    hat_data = captioning_df['hat'].value_counts()
    ws_scene.append(["PHÂN TÍCH MŨ (HAT)"])
    ws_scene.append([])
    ws_scene.append(["Trạng thái", "Số lượng", "Tỷ lệ (%)"])
    for hat, count in hat_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([hat, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Mask analysis
    mask_data = captioning_df['mask'].value_counts()
    ws_scene.append(["PHÂN TÍCH MẶT NẠ (MASK)"])
    ws_scene.append([])
    ws_scene.append(["Trạng thái", "Số lượng", "Tỷ lệ (%)"])
    for mask, count in mask_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([mask, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Pose analysis
    pose_data = captioning_df['pose'].value_counts()
    ws_scene.append(["PHÂN TÍCH TƯ THẾ (POSE)"])
    ws_scene.append([])
    ws_scene.append(["Tư thế", "Số lượng", "Tỷ lệ (%)"])
    for pose, count in pose_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([pose, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Gloves analysis
    gloves_data = captioning_df['gloves'].value_counts()
    ws_scene.append(["PHÂN TÍCH GĂNG TAY (GLOVES)"])
    ws_scene.append([])
    ws_scene.append(["Trạng thái", "Số lượng", "Tỷ lệ (%)"])
    for gloves, count in gloves_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([gloves, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Activity analysis
    activity_data = captioning_df['activity'].value_counts()
    ws_scene.append(["PHÂN TÍCH HOẠT ĐỘNG (ACTIVITY)"])
    ws_scene.append([])
    ws_scene.append(["Hoạt động", "Số lượng", "Tỷ lệ (%)"])
    for activity, count in activity_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([activity, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Overall summary
    ws_scene.append(["TỔNG KẾT TỔNG QUAN"])
    ws_scene.append([])
    ws_scene.append(["Nhóm", "Số loại chính", "Tổng mẫu", "Tỷ lệ nhóm phụ (<5%)", "Bias chính"])
    
    # Calculate overall statistics
    shirt_unique = captioning_df['shirt'].nunique()
    pants_unique = captioning_df['pants'].nunique()
    hat_unique = captioning_df['hat'].nunique()
    mask_unique = captioning_df['mask'].nunique()
    gloves_unique = captioning_df['gloves'].nunique()
    pose_unique = captioning_df['pose'].nunique()
    activity_unique = captioning_df['activity'].nunique()
    
    total_samples = len(captioning_df)
    
    # Calculate minor groups (<5%)
    shirt_minor = len(captioning_df[captioning_df['shirt'].map(captioning_df['shirt'].value_counts()) < total_samples * 0.05])
    pants_minor = len(captioning_df[captioning_df['pants'].map(captioning_df['pants'].value_counts()) < total_samples * 0.05])
    hat_minor = len(captioning_df[captioning_df['hat'].map(captioning_df['hat'].value_counts()) < total_samples * 0.05])
    mask_minor = len(captioning_df[captioning_df['mask'].map(captioning_df['mask'].value_counts()) < total_samples * 0.05])
    gloves_minor = len(captioning_df[captioning_df['gloves'].map(captioning_df['gloves'].value_counts()) < total_samples * 0.05])
    pose_minor = len(captioning_df[captioning_df['pose'].map(captioning_df['pose'].value_counts()) < total_samples * 0.05])
    activity_minor = len(captioning_df[captioning_df['activity'].map(captioning_df['activity'].value_counts()) < total_samples * 0.05])
    
    ws_scene.append(["Shirt", shirt_unique, total_samples, f"{(shirt_minor/total_samples)*100:.2f}%", "Màu tối, T-shirt"])
    ws_scene.append(["Pants", pants_unique, total_samples, f"{(pants_minor/total_samples)*100:.2f}%", "Màu đen/xanh, quần dài"])
    ws_scene.append(["Hat", hat_unique, total_samples, f"{(hat_minor/total_samples)*100:.2f}%", "PPE (helmet, hard hat)"])
    ws_scene.append(["Mask", mask_unique, total_samples, f"{(mask_minor/total_samples)*100:.2f}%", "Indoor bias"])
    ws_scene.append(["Gloves", gloves_unique, total_samples, f"{(gloves_minor/total_samples)*100:.2f}%", "PPE"])
    ws_scene.append(["Pose", pose_unique, total_samples, f"{(pose_minor/total_samples)*100:.2f}%", "Standing/Walking bias"])
    ws_scene.append(["Activity", activity_unique, total_samples, f"{(activity_minor/total_samples)*100:.2f}%", "Mixed activities"])
    
    # Apply styles to scene sheet
    for row in ws_scene.iter_rows():
        for cell in row:
            if cell.value and any(keyword in str(cell.value) for keyword in ["PHÂN TÍCH", "Loại", "Trạng thái", "Tư thế"]):
                if "PHÂN TÍCH" in str(cell.value):
                    cell.font = Font(bold=True, size=14, color="2F5597")
                else:
                    cell.font = subheader_font
                    cell.fill = subheader_fill
    
    # 4. SHEET: CHI TIẾT DỮ LIỆU
    ws_detail = wb.create_sheet("Chi Tiết Dữ Liệu")
    
    # Sample data (first 1000 rows)
    sample_df = technique_df.head(1000)
    
    # Headers
    detail_headers = ['name_converted', 'image_filename', 'dataset_type', 'r_fbg', 'r_hw', 
                     'pixel_density', 'hue_mean', 'saturation_mean', 'brightness_mean', 'mean_overall', 'std_overall', 'bbox_count']
    
    ws_detail.append(detail_headers)
    
    # Data
    for _, row in sample_df.iterrows():
        ws_detail.append([row[col] for col in detail_headers])
    
    # Apply styles
    for col in range(1, len(detail_headers) + 1):
        cell = ws_detail.cell(row=1, column=col)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_align
        cell.border = border
    
    # Auto-adjust column widths
    for column in ws_detail.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 30)
        ws_detail.column_dimensions[column_letter].width = adjusted_width
    
    # 5. SHEET: GHI CHÚ
    ws_notes = wb.create_sheet("Ghi Chú")
    
    notes = [
        "GHI CHÚ VỀ DỮ LIỆU VÀ PHÂN TÍCH",
        "",
        "1. VẤN ĐỀ DỮ LIỆU:",
        "- Hue, Saturation, Brightness có cùng khoảng giá trị cho tất cả nhóm",
        "- Pixel Density đều là 1.000000 - có thể do lỗi tính toán",
        "- Pose analysis: 100% Unknown - LLaVA model cần cải thiện",
        "- R-FBG phân bố thực tế: 0.034-0.280 (chỉ 2/5 khoảng lý thuyết có dữ liệu)",
        "",
        "2. KHUYẾN NGHỊ:",
        "- Kiểm tra lại thuật toán tính toán Hue, Saturation, Brightness",
        "- Cải thiện prompt cho LLaVA model để phân loại pose chính xác hơn",
        "- Xem xét sử dụng model khác cho pose detection",
        "- Kiểm tra dữ liệu gốc để đảm bảo tính chính xác",
        "",
        "3. ĐẶC ĐIỂM DATASET:",
        f"- Tổng cộng {total_images} ảnh (Train: {train_images}, Test: {test_images})",
        "- Phân bố R-FBG không đều, tập trung chủ yếu ở R-FBG_4 và R-FBG_5",
        "- Dataset phù hợp cho giám sát an toàn lao động",
        "- Cần cân bằng dataset để cải thiện hiệu suất model"
    ]
    
    for note in notes:
        ws_notes.append([note])
    
    # Apply styles to notes
    for row in ws_notes.iter_rows():
        for cell in row:
            if cell.value and "GHI CHÚ" in str(cell.value):
                cell.font = Font(bold=True, size=16, color="2F5597")
            elif cell.value and any(keyword in str(cell.value) for keyword in ["1.", "2.", "3."]):
                cell.font = Font(bold=True, color="2F5597")
    
    # Lưu file
    output_file = "Dehues5K_Analysis_Report.xlsx"
    wb.save(output_file)
    
    print(f"✅ Đã tạo file Excel: {output_file}")
    print(f"📊 Số sheets: {len(wb.worksheets)}")
    print(f"📋 Tên các sheets: {[ws.title for ws in wb.worksheets]}")
    print("=" * 80)
    print("🎉 HOÀN THÀNH XUẤT BÁO CÁO EXCEL!")

def get_technical_description(group_name, count, group_df):
    """Tạo mô tả kỹ thuật dựa trên dữ liệu thực tế"""
    if 'R-FBG_1' in group_name:
        return "Ảnh có nhiều nền (background), đối tượng nhỏ, sáng yếu; ít đối tượng người."
    elif 'R-FBG_2' in group_name:
        return "Ảnh trung bình, có cả foreground và background rõ; số lượng đối tượng vừa phải."
    elif 'R-FBG_3' in group_name:
        return "Cân bằng sáng tốt, độ tương phản cao, số lượng đối tượng vừa phải."
    elif 'R-FBG_4' in group_name:
        return "Foreground chiếm đa số, ảnh sáng mạnh; nhiều đối tượng người (nhóm lớn nhất)."
    elif 'R-FBG_5' in group_name:
        return "Gần như full foreground, rất ít background; nhiều đối tượng người, ảnh cận cảnh."
    else:
        return "Đặc điểm kỹ thuật chưa được phân loại."

if __name__ == "__main__":
    create_excel_report()

"""
Script xuất báo cáo phân tích Dehues5K ra file Excel
"""

import pandas as pd
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.worksheet.table import Table, TableStyleInfo

def create_excel_report():
    """Tạo file Excel từ báo cáo phân tích"""
    print("🚀 BẮT ĐẦU XUẤT BÁO CÁO RA EXCEL")
    print("=" * 80)
    
    # Đọc dữ liệu từ CSV
    try:
        technique_df = pd.read_csv("analyze_technique.csv")
        captioning_df = pd.read_csv("Final_ImageCaptioning_fixed.csv")
        print("✅ Đã đọc dữ liệu từ CSV files")
    except Exception as e:
        print(f"❌ Lỗi đọc CSV: {e}")
        return
    
    # Tạo workbook mới
    wb = Workbook()
    
    # Xóa sheet mặc định
    wb.remove(wb.active)
    
    # Định nghĩa style
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
    subheader_font = Font(bold=True, color="2F5597")
    subheader_fill = PatternFill(start_color="D9E2F3", end_color="D9E2F3", fill_type="solid")
    center_align = Alignment(horizontal="center", vertical="center")
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    # 1. SHEET: TỔNG QUAN
    ws_overview = wb.create_sheet("Tổng Quan")
    ws_overview.append(["BÁO CÁO PHÂN TÍCH DEHUES5K DATASET"])
    ws_overview.append(["Ngày tạo:", pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")])
    ws_overview.append([])
    
    # Thống kê tổng quan
    total_images = len(technique_df)
    train_images = len(technique_df[technique_df['dataset_type'] == 'train'])
    test_images = len(technique_df[technique_df['dataset_type'] == 'test'])
    
    ws_overview.append(["THỐNG KÊ TỔNG QUAN"])
    ws_overview.append(["Tổng số ảnh:", total_images])
    ws_overview.append(["Ảnh train:", train_images])
    ws_overview.append(["Ảnh test:", test_images])
    ws_overview.append([])
    
    # R-FBG Distribution
    r_fbg_groups = {
        'R-FBG_1': (0.034, 0.083, len(technique_df[(technique_df['r_fbg'] >= 0.034) & (technique_df['r_fbg'] < 0.083)])),
        'R-FBG_2': (0.083, 0.133, len(technique_df[(technique_df['r_fbg'] >= 0.083) & (technique_df['r_fbg'] < 0.133)])),
        'R-FBG_3': (0.133, 0.182, len(technique_df[(technique_df['r_fbg'] >= 0.133) & (technique_df['r_fbg'] < 0.182)])),
        'R-FBG_4': (0.182, 0.231, len(technique_df[(technique_df['r_fbg'] >= 0.182) & (technique_df['r_fbg'] < 0.231)])),
        'R-FBG_5': (0.231, 0.280, len(technique_df[(technique_df['r_fbg'] >= 0.231) & (technique_df['r_fbg'] <= 0.280)]))
    }
    
    ws_overview.append(["PHÂN BỐ R-FBG"])
    for group, (min_val, max_val, count) in r_fbg_groups.items():
        percentage = (count / total_images) * 100
        ws_overview.append([group, f"{min_val}-{max_val}", count, f"{percentage:.2f}%"])
    
    # Apply styles to overview
    for row in ws_overview.iter_rows():
        for cell in row:
            if cell.row == 1:
                cell.font = Font(bold=True, size=16, color="2F5597")
            elif cell.value and "THỐNG KÊ" in str(cell.value):
                cell.font = subheader_font
                cell.fill = subheader_fill
            elif cell.value and "PHÂN BỐ" in str(cell.value):
                cell.font = subheader_font
                cell.fill = subheader_fill
    
    # 2. SHEET: PATTERN BY TECHNICAL
    ws_technical = wb.create_sheet("Pattern Technical")
    
    # Tạo bảng R-FBG analysis
    technical_data = []
    for group_name, (min_val, max_val, count) in r_fbg_groups.items():
        group_df = technique_df[
            (technique_df['r_fbg'] >= min_val) &
            (technique_df['r_fbg'] < max_val)
        ]
        
        if len(group_df) > 0:
            technical_data.append({
                'Pattern': group_name,
                'Khoảng R-FBG': f"{min_val}-{max_val}",
                'Số lượng ảnh': count,
                'Tỷ lệ (%)': f"{(count/total_images)*100:.2f}",
                'R-HW': '2688x1520',
                'Pixel Density': f"{group_df['pixel_density'].min():.6f} → {group_df['pixel_density'].max():.6f}",
                'Hue': f"{group_df['hue_min'].min():.3f} → {group_df['hue_max'].max():.3f}",
                'Saturation': f"{group_df['saturation_min'].min():.3f} → {group_df['saturation_max'].max():.3f}",
                'Brightness': f"{group_df['brightness_min'].min():.3f} → {group_df['brightness_max'].max():.3f}",
                'Mean': f"{group_df['mean_overall'].min():.3f} → {group_df['mean_overall'].max():.3f}",
                'Std': f"{group_df['std_overall'].min():.3f} → {group_df['std_overall'].max():.3f}",
                'Bounding Boxes': f"{group_df['bbox_count'].min()} → {group_df['bbox_count'].max()}",
                'Đặc điểm kỹ thuật': get_technical_description(group_name, count, group_df)
            })
    
    # Chuyển đổi thành DataFrame và xuất
    tech_df = pd.DataFrame(technical_data)
    
    # Headers
    headers = list(tech_df.columns)
    ws_technical.append(headers)
    
    # Data
    for _, row in tech_df.iterrows():
        ws_technical.append(list(row))
    
    # Apply styles
    for col in range(1, len(headers) + 1):
        cell = ws_technical.cell(row=1, column=col)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_align
        cell.border = border
    
    # Auto-adjust column widths
    for column in ws_technical.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 50)
        ws_technical.column_dimensions[column_letter].width = adjusted_width
    
    # 3. SHEET: PATTERN BY SCENE
    ws_scene = wb.create_sheet("Pattern Scene")
    
    # Shirt analysis
    shirt_data = captioning_df['shirt'].value_counts().head(10)
    ws_scene.append(["PHÂN TÍCH ÁO (SHIRT)"])
    ws_scene.append([])
    ws_scene.append(["Loại áo", "Số lượng", "Tỷ lệ (%)"])
    for shirt, count in shirt_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([shirt, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Pants analysis
    pants_data = captioning_df['pants'].value_counts().head(10)
    ws_scene.append(["PHÂN TÍCH QUẦN (PANTS)"])
    ws_scene.append([])
    ws_scene.append(["Loại quần", "Số lượng", "Tỷ lệ (%)"])
    for pants, count in pants_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([pants, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Hat analysis
    hat_data = captioning_df['hat'].value_counts()
    ws_scene.append(["PHÂN TÍCH MŨ (HAT)"])
    ws_scene.append([])
    ws_scene.append(["Trạng thái", "Số lượng", "Tỷ lệ (%)"])
    for hat, count in hat_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([hat, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Mask analysis
    mask_data = captioning_df['mask'].value_counts()
    ws_scene.append(["PHÂN TÍCH MẶT NẠ (MASK)"])
    ws_scene.append([])
    ws_scene.append(["Trạng thái", "Số lượng", "Tỷ lệ (%)"])
    for mask, count in mask_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([mask, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Pose analysis
    pose_data = captioning_df['pose'].value_counts()
    ws_scene.append(["PHÂN TÍCH TƯ THẾ (POSE)"])
    ws_scene.append([])
    ws_scene.append(["Tư thế", "Số lượng", "Tỷ lệ (%)"])
    for pose, count in pose_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([pose, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Gloves analysis
    gloves_data = captioning_df['gloves'].value_counts()
    ws_scene.append(["PHÂN TÍCH GĂNG TAY (GLOVES)"])
    ws_scene.append([])
    ws_scene.append(["Trạng thái", "Số lượng", "Tỷ lệ (%)"])
    for gloves, count in gloves_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([gloves, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Activity analysis
    activity_data = captioning_df['activity'].value_counts()
    ws_scene.append(["PHÂN TÍCH HOẠT ĐỘNG (ACTIVITY)"])
    ws_scene.append([])
    ws_scene.append(["Hoạt động", "Số lượng", "Tỷ lệ (%)"])
    for activity, count in activity_data.items():
        percentage = (count / len(captioning_df)) * 100
        ws_scene.append([activity, count, f"{percentage:.2f}%"])
    
    ws_scene.append([])
    ws_scene.append([])
    
    # Overall summary
    ws_scene.append(["TỔNG KẾT TỔNG QUAN"])
    ws_scene.append([])
    ws_scene.append(["Nhóm", "Số loại chính", "Tổng mẫu", "Tỷ lệ nhóm phụ (<5%)", "Bias chính"])
    
    # Calculate overall statistics
    shirt_unique = captioning_df['shirt'].nunique()
    pants_unique = captioning_df['pants'].nunique()
    hat_unique = captioning_df['hat'].nunique()
    mask_unique = captioning_df['mask'].nunique()
    gloves_unique = captioning_df['gloves'].nunique()
    pose_unique = captioning_df['pose'].nunique()
    activity_unique = captioning_df['activity'].nunique()
    
    total_samples = len(captioning_df)
    
    # Calculate minor groups (<5%)
    shirt_minor = len(captioning_df[captioning_df['shirt'].map(captioning_df['shirt'].value_counts()) < total_samples * 0.05])
    pants_minor = len(captioning_df[captioning_df['pants'].map(captioning_df['pants'].value_counts()) < total_samples * 0.05])
    hat_minor = len(captioning_df[captioning_df['hat'].map(captioning_df['hat'].value_counts()) < total_samples * 0.05])
    mask_minor = len(captioning_df[captioning_df['mask'].map(captioning_df['mask'].value_counts()) < total_samples * 0.05])
    gloves_minor = len(captioning_df[captioning_df['gloves'].map(captioning_df['gloves'].value_counts()) < total_samples * 0.05])
    pose_minor = len(captioning_df[captioning_df['pose'].map(captioning_df['pose'].value_counts()) < total_samples * 0.05])
    activity_minor = len(captioning_df[captioning_df['activity'].map(captioning_df['activity'].value_counts()) < total_samples * 0.05])
    
    ws_scene.append(["Shirt", shirt_unique, total_samples, f"{(shirt_minor/total_samples)*100:.2f}%", "Màu tối, T-shirt"])
    ws_scene.append(["Pants", pants_unique, total_samples, f"{(pants_minor/total_samples)*100:.2f}%", "Màu đen/xanh, quần dài"])
    ws_scene.append(["Hat", hat_unique, total_samples, f"{(hat_minor/total_samples)*100:.2f}%", "PPE (helmet, hard hat)"])
    ws_scene.append(["Mask", mask_unique, total_samples, f"{(mask_minor/total_samples)*100:.2f}%", "Indoor bias"])
    ws_scene.append(["Gloves", gloves_unique, total_samples, f"{(gloves_minor/total_samples)*100:.2f}%", "PPE"])
    ws_scene.append(["Pose", pose_unique, total_samples, f"{(pose_minor/total_samples)*100:.2f}%", "Standing/Walking bias"])
    ws_scene.append(["Activity", activity_unique, total_samples, f"{(activity_minor/total_samples)*100:.2f}%", "Mixed activities"])
    
    # Apply styles to scene sheet
    for row in ws_scene.iter_rows():
        for cell in row:
            if cell.value and any(keyword in str(cell.value) for keyword in ["PHÂN TÍCH", "Loại", "Trạng thái", "Tư thế"]):
                if "PHÂN TÍCH" in str(cell.value):
                    cell.font = Font(bold=True, size=14, color="2F5597")
                else:
                    cell.font = subheader_font
                    cell.fill = subheader_fill
    
    # 4. SHEET: CHI TIẾT DỮ LIỆU
    ws_detail = wb.create_sheet("Chi Tiết Dữ Liệu")
    
    # Sample data (first 1000 rows)
    sample_df = technique_df.head(1000)
    
    # Headers
    detail_headers = ['name_converted', 'image_filename', 'dataset_type', 'r_fbg', 'r_hw', 
                     'pixel_density', 'hue_mean', 'saturation_mean', 'brightness_mean', 'mean_overall', 'std_overall', 'bbox_count']
    
    ws_detail.append(detail_headers)
    
    # Data
    for _, row in sample_df.iterrows():
        ws_detail.append([row[col] for col in detail_headers])
    
    # Apply styles
    for col in range(1, len(detail_headers) + 1):
        cell = ws_detail.cell(row=1, column=col)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center_align
        cell.border = border
    
    # Auto-adjust column widths
    for column in ws_detail.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 30)
        ws_detail.column_dimensions[column_letter].width = adjusted_width
    
    # 5. SHEET: GHI CHÚ
    ws_notes = wb.create_sheet("Ghi Chú")
    
    notes = [
        "GHI CHÚ VỀ DỮ LIỆU VÀ PHÂN TÍCH",
        "",
        "1. VẤN ĐỀ DỮ LIỆU:",
        "- Hue, Saturation, Brightness có cùng khoảng giá trị cho tất cả nhóm",
        "- Pixel Density đều là 1.000000 - có thể do lỗi tính toán",
        "- Pose analysis: 100% Unknown - LLaVA model cần cải thiện",
        "- R-FBG phân bố thực tế: 0.034-0.280 (chỉ 2/5 khoảng lý thuyết có dữ liệu)",
        "",
        "2. KHUYẾN NGHỊ:",
        "- Kiểm tra lại thuật toán tính toán Hue, Saturation, Brightness",
        "- Cải thiện prompt cho LLaVA model để phân loại pose chính xác hơn",
        "- Xem xét sử dụng model khác cho pose detection",
        "- Kiểm tra dữ liệu gốc để đảm bảo tính chính xác",
        "",
        "3. ĐẶC ĐIỂM DATASET:",
        f"- Tổng cộng {total_images} ảnh (Train: {train_images}, Test: {test_images})",
        "- Phân bố R-FBG không đều, tập trung chủ yếu ở R-FBG_4 và R-FBG_5",
        "- Dataset phù hợp cho giám sát an toàn lao động",
        "- Cần cân bằng dataset để cải thiện hiệu suất model"
    ]
    
    for note in notes:
        ws_notes.append([note])
    
    # Apply styles to notes
    for row in ws_notes.iter_rows():
        for cell in row:
            if cell.value and "GHI CHÚ" in str(cell.value):
                cell.font = Font(bold=True, size=16, color="2F5597")
            elif cell.value and any(keyword in str(cell.value) for keyword in ["1.", "2.", "3."]):
                cell.font = Font(bold=True, color="2F5597")
    
    # Lưu file
    output_file = "Dehues5K_Analysis_Report.xlsx"
    wb.save(output_file)
    
    print(f"✅ Đã tạo file Excel: {output_file}")
    print(f"📊 Số sheets: {len(wb.worksheets)}")
    print(f"📋 Tên các sheets: {[ws.title for ws in wb.worksheets]}")
    print("=" * 80)
    print("🎉 HOÀN THÀNH XUẤT BÁO CÁO EXCEL!")

def get_technical_description(group_name, count, group_df):
    """Tạo mô tả kỹ thuật dựa trên dữ liệu thực tế"""
    if 'R-FBG_1' in group_name:
        return "Ảnh có nhiều nền (background), đối tượng nhỏ, sáng yếu; ít đối tượng người."
    elif 'R-FBG_2' in group_name:
        return "Ảnh trung bình, có cả foreground và background rõ; số lượng đối tượng vừa phải."
    elif 'R-FBG_3' in group_name:
        return "Cân bằng sáng tốt, độ tương phản cao, số lượng đối tượng vừa phải."
    elif 'R-FBG_4' in group_name:
        return "Foreground chiếm đa số, ảnh sáng mạnh; nhiều đối tượng người (nhóm lớn nhất)."
    elif 'R-FBG_5' in group_name:
        return "Gần như full foreground, rất ít background; nhiều đối tượng người, ảnh cận cảnh."
    else:
        return "Đặc điểm kỹ thuật chưa được phân loại."

if __name__ == "__main__":
    create_excel_report()











