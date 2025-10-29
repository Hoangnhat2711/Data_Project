#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script tạo Final_ImageCaptioning_fixed_ver2.csv
Thêm các cột: pixel_density, hue_mean, sat_mean, val_mean, mean, std, Pattern
"""

import pandas as pd
import numpy as np

def create_enhanced_csv():
    """Tạo file CSV nâng cao với thông số kỹ thuật và Pattern"""
    
    print("🚀 BẮT ĐẦU TẠO FILE CSV NÂNG CAO")
    print("=" * 80)
    
    # Đọc file gốc
    try:
        df_captioning = pd.read_csv('Final_ImageCaptioning_fixed.csv')
        print(f"✅ Đã đọc Final_ImageCaptioning_fixed.csv: {len(df_captioning)} dòng")
    except FileNotFoundError:
        print("❌ Không tìm thấy file Final_ImageCaptioning_fixed.csv")
        return
    
    # Đọc file thông số kỹ thuật
    try:
        df_technique = pd.read_csv('analyze_technique.csv')
        print(f"✅ Đã đọc analyze_technique.csv: {len(df_technique)} dòng")
    except FileNotFoundError:
        print("❌ Không tìm thấy file analyze_technique.csv")
        return
    
    # Merge dữ liệu dựa trên name_converted
    print("🔄 Đang merge dữ liệu...")
    df_enhanced = df_captioning.merge(
        df_technique[['name_converted', 'pixel_density', 'hue_mean', 'saturation_mean', 
                     'brightness_mean', 'mean_overall', 'std_overall', 'r_fbg']], 
        on='name_converted', 
        how='left'
    )
    
    # Đổi tên cột cho phù hợp
    df_enhanced = df_enhanced.rename(columns={
        'saturation_mean': 'sat_mean',
        'brightness_mean': 'val_mean', 
        'mean_overall': 'mean',
        'std_overall': 'std'
    })
    
    # Tạo cột Pattern dựa trên r_fbg
    print("🔄 Đang tạo cột Pattern...")
    def assign_pattern(r_fbg):
        """Gán Pattern dựa trên giá trị r_fbg"""
        if pd.isna(r_fbg):
            return "Unknown"
        elif r_fbg <= 0.083:
            return "R-FBG_1"
        elif r_fbg <= 0.133:
            return "R-FBG_2"
        elif r_fbg <= 0.182:
            return "R-FBG_3"
        elif r_fbg <= 0.231:
            return "R-FBG_4"
        else:
            return "R-FBG_5"
    
    df_enhanced['Pattern'] = df_enhanced['r_fbg'].apply(assign_pattern)
    
    # Sắp xếp lại thứ tự cột
    print("🔄 Đang sắp xếp thứ tự cột...")
    
    # Tạo danh sách cột mới với thứ tự mong muốn (các cột mới ở phía sau)
    new_columns = [
        'line_number', 'name_converted', 'image_filename', 'width', 'height',
        'person_id', 'bbox_x1', 'bbox_y1', 'bbox_x2', 'bbox_y2',
        'hat', 'hat_type', 'hat_color', 'mask', 'gloves', 'shirt', 'pants', 'shoes',
        'pose', 'activity', 'dataset_type',
        'pixel_density', 'hue_mean', 'sat_mean', 'val_mean', 'mean', 'std', 'Pattern'
    ]
    
    # Chọn các cột có trong dataframe
    available_columns = [col for col in new_columns if col in df_enhanced.columns]
    df_final = df_enhanced[available_columns]
    
    # Lưu file
    output_file = "Final_ImageCaptioning_fixed_ver2.csv"
    df_final.to_csv(output_file, index=False)
    
    print(f"✅ Đã tạo file: {output_file}")
    print(f"📊 Tổng số dòng: {len(df_final)}")
    print(f"📊 Tổng số cột: {len(df_final.columns)}")
    
    # Hiển thị thống kê Pattern
    print("\n📈 THỐNG KÊ PATTERN:")
    pattern_counts = df_final['Pattern'].value_counts()
    for pattern, count in pattern_counts.items():
        percentage = (count / len(df_final)) * 100
        print(f"  {pattern}: {count} ({percentage:.2f}%)")
    
    # Hiển thị một vài dòng mẫu
    print("\n📋 MẪU DỮ LIỆU (5 dòng đầu):")
    print(df_final[['name_converted', 'image_filename', 'Pattern', 'pixel_density', 'hue_mean', 'sat_mean', 'val_mean', 'mean', 'std']].head())
    
    print("=" * 80)
    print("🎉 HOÀN THÀNH TẠO FILE CSV NÂNG CAO!")

if __name__ == "__main__":
    create_enhanced_csv()

"""
Script tạo Final_ImageCaptioning_fixed_ver2.csv
Thêm các cột: pixel_density, hue_mean, sat_mean, val_mean, mean, std, Pattern
"""

import pandas as pd
import numpy as np

def create_enhanced_csv():
    """Tạo file CSV nâng cao với thông số kỹ thuật và Pattern"""
    
    print("🚀 BẮT ĐẦU TẠO FILE CSV NÂNG CAO")
    print("=" * 80)
    
    # Đọc file gốc
    try:
        df_captioning = pd.read_csv('Final_ImageCaptioning_fixed.csv')
        print(f"✅ Đã đọc Final_ImageCaptioning_fixed.csv: {len(df_captioning)} dòng")
    except FileNotFoundError:
        print("❌ Không tìm thấy file Final_ImageCaptioning_fixed.csv")
        return
    
    # Đọc file thông số kỹ thuật
    try:
        df_technique = pd.read_csv('analyze_technique.csv')
        print(f"✅ Đã đọc analyze_technique.csv: {len(df_technique)} dòng")
    except FileNotFoundError:
        print("❌ Không tìm thấy file analyze_technique.csv")
        return
    
    # Merge dữ liệu dựa trên name_converted
    print("🔄 Đang merge dữ liệu...")
    df_enhanced = df_captioning.merge(
        df_technique[['name_converted', 'pixel_density', 'hue_mean', 'saturation_mean', 
                     'brightness_mean', 'mean_overall', 'std_overall', 'r_fbg']], 
        on='name_converted', 
        how='left'
    )
    
    # Đổi tên cột cho phù hợp
    df_enhanced = df_enhanced.rename(columns={
        'saturation_mean': 'sat_mean',
        'brightness_mean': 'val_mean', 
        'mean_overall': 'mean',
        'std_overall': 'std'
    })
    
    # Tạo cột Pattern dựa trên r_fbg
    print("🔄 Đang tạo cột Pattern...")
    def assign_pattern(r_fbg):
        """Gán Pattern dựa trên giá trị r_fbg"""
        if pd.isna(r_fbg):
            return "Unknown"
        elif r_fbg <= 0.083:
            return "R-FBG_1"
        elif r_fbg <= 0.133:
            return "R-FBG_2"
        elif r_fbg <= 0.182:
            return "R-FBG_3"
        elif r_fbg <= 0.231:
            return "R-FBG_4"
        else:
            return "R-FBG_5"
    
    df_enhanced['Pattern'] = df_enhanced['r_fbg'].apply(assign_pattern)
    
    # Sắp xếp lại thứ tự cột
    print("🔄 Đang sắp xếp thứ tự cột...")
    
    # Tạo danh sách cột mới với thứ tự mong muốn (các cột mới ở phía sau)
    new_columns = [
        'line_number', 'name_converted', 'image_filename', 'width', 'height',
        'person_id', 'bbox_x1', 'bbox_y1', 'bbox_x2', 'bbox_y2',
        'hat', 'hat_type', 'hat_color', 'mask', 'gloves', 'shirt', 'pants', 'shoes',
        'pose', 'activity', 'dataset_type',
        'pixel_density', 'hue_mean', 'sat_mean', 'val_mean', 'mean', 'std', 'Pattern'
    ]
    
    # Chọn các cột có trong dataframe
    available_columns = [col for col in new_columns if col in df_enhanced.columns]
    df_final = df_enhanced[available_columns]
    
    # Lưu file
    output_file = "Final_ImageCaptioning_fixed_ver2.csv"
    df_final.to_csv(output_file, index=False)
    
    print(f"✅ Đã tạo file: {output_file}")
    print(f"📊 Tổng số dòng: {len(df_final)}")
    print(f"📊 Tổng số cột: {len(df_final.columns)}")
    
    # Hiển thị thống kê Pattern
    print("\n📈 THỐNG KÊ PATTERN:")
    pattern_counts = df_final['Pattern'].value_counts()
    for pattern, count in pattern_counts.items():
        percentage = (count / len(df_final)) * 100
        print(f"  {pattern}: {count} ({percentage:.2f}%)")
    
    # Hiển thị một vài dòng mẫu
    print("\n📋 MẪU DỮ LIỆU (5 dòng đầu):")
    print(df_final[['name_converted', 'image_filename', 'Pattern', 'pixel_density', 'hue_mean', 'sat_mean', 'val_mean', 'mean', 'std']].head())
    
    print("=" * 80)
    print("🎉 HOÀN THÀNH TẠO FILE CSV NÂNG CAO!")

if __name__ == "__main__":
    create_enhanced_csv()











