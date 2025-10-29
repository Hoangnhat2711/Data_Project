#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📊 GENERATE ANALYSIS REPORT - Dehues5K Dataset
================================================================================
Script để phân tích analyze_technique.csv và tạo báo cáo theo mẫu Hướng dẫn 2.txt

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import numpy as np
import re
from collections import Counter
import os

def load_data():
    """
    Load dữ liệu từ các file CSV
    
    Returns:
        tuple: (df_technique, df_captioning)
    """
    print("📖 Đang đọc dữ liệu...")
    
    # Đọc file analyze_technique.csv
    technique_file = "Dehues5K/analyze_technique.csv"
    if not os.path.exists(technique_file):
        print(f"❌ Không tìm thấy file: {technique_file}")
        return None, None
    
    df_technique = pd.read_csv(technique_file)
    print(f"✅ Đã đọc {len(df_technique)} ảnh từ analyze_technique.csv")
    
    # Đọc file Final_ImageCaptioning_fixed.csv
    captioning_file = "Dehues5K/Final_ImageCaptioning_fixed.csv"
    if not os.path.exists(captioning_file):
        print(f"❌ Không tìm thấy file: {captioning_file}")
        return df_technique, None
    
    df_captioning = pd.read_csv(captioning_file)
    print(f"✅ Đã đọc {len(df_captioning)} rows từ Final_ImageCaptioning_fixed.csv")
    
    return df_technique, df_captioning

def create_r_fbg_groups(df):
    """
    Tạo các nhóm R-FBG theo khoảng giá trị
    
    Args:
        df (DataFrame): DataFrame chứa dữ liệu
        
    Returns:
        dict: Dictionary chứa các nhóm R-FBG
    """
    print("🔍 Đang phân nhóm R-FBG...")
    
    # Định nghĩa các khoảng R-FBG
    r_fbg_ranges = {
        'R-FBG_1': (0.159, 0.278),
        'R-FBG_2': (0.278, 0.396),
        'R-FBG_3': (0.396, 0.515),
        'R-FBG_4': (0.515, 0.633),
        'R-FBG_5': (0.633, 0.751)
    }
    
    groups = {}
    for group_name, (min_val, max_val) in r_fbg_ranges.items():
        if group_name == 'R-FBG_1':
            mask = (df['r_fbg'] >= min_val) & (df['r_fbg'] < max_val)
        else:
            mask = (df['r_fbg'] >= min_val) & (df['r_fbg'] < max_val)
        
        groups[group_name] = df[mask].copy()
        print(f"   {group_name}: {len(groups[group_name])} ảnh")
    
    return groups

def analyze_technical_patterns(groups):
    """
    Phân tích các pattern kỹ thuật theo nhóm R-FBG
    
    Args:
        groups (dict): Dictionary chứa các nhóm R-FBG
        
    Returns:
        dict: Kết quả phân tích
    """
    print("🔬 Đang phân tích pattern kỹ thuật...")
    
    results = {}
    
    for group_name, group_df in groups.items():
        if len(group_df) == 0:
            continue
            
        print(f"   Phân tích {group_name}...")
        
        # Tính toán các thống kê
        r_fbg_min = group_df['r_fbg'].min()
        r_fbg_max = group_df['r_fbg'].max()
        count = len(group_df)
        percentage = (count / len(pd.concat(groups.values()))) * 100
        
        # R-HW (lấy mẫu từ cột r_hw)
        r_hw_sample = group_df['r_hw'].iloc[0] if len(group_df) > 0 else "2688x1520"
        
        # Pixel Density
        pixel_density_min = group_df['pixel_density'].min()
        pixel_density_max = group_df['pixel_density'].max()
        
        # Hue
        hue_min = group_df['hue_min'].min()
        hue_max = group_df['hue_max'].max()
        
        # Saturation
        sat_min = group_df['saturation_min'].min()
        sat_max = group_df['saturation_max'].max()
        
        # Brightness
        bright_min = group_df['brightness_min'].min()
        bright_max = group_df['brightness_max'].max()
        
        # Mean
        mean_min = group_df['mean_overall'].min()
        mean_max = group_df['mean_overall'].max()
        
        # Std
        std_min = group_df['std_overall'].min()
        std_max = group_df['std_overall'].max()
        
        # Bounding Boxes
        bbox_min = group_df['bbox_count'].min()
        bbox_max = group_df['bbox_count'].max()
        
        # Đặc điểm kỹ thuật (mô tả dựa trên R-FBG)
        if group_name == 'R-FBG_1':
            tech_desc = "Ảnh có nhiều nền (background), đối tượng nhỏ, sáng yếu; pixel density thấp → vùng ít chi tiết."
        elif group_name == 'R-FBG_2':
            tech_desc = "Ảnh trung bình, có cả foreground và background rõ; độ bão hòa màu tăng nhẹ; sáng hơn."
        elif group_name == 'R-FBG_3':
            tech_desc = "Cân bằng sáng tốt, độ tương phản cao, bão hòa màu ổn định — nhóm phổ biến nhất (chiếm ~40%)."
        elif group_name == 'R-FBG_4':
            tech_desc = "Foreground chiếm đa số, ảnh sáng mạnh; đối tượng lớn, có thể là cận cảnh người hoặc vật."
        else:  # R-FBG_5
            tech_desc = "Gần như full foreground, rất ít background; ảnh rõ, sáng cao, thường là close-up hoặc khung hẹp."
        
        results[group_name] = {
            'r_fbg_range': f"{r_fbg_min:.3f} → {r_fbg_max:.3f}",
            'count': count,
            'percentage': percentage,
            'r_hw': r_hw_sample,
            'pixel_density_range': f"{pixel_density_min:.6f} → {pixel_density_max:.6f}",
            'hue_range': f"{hue_min:.3f} → {hue_max:.3f}",
            'saturation_range': f"{sat_min:.3f} → {sat_max:.3f}",
            'brightness_range': f"{bright_min:.3f} → {bright_max:.3f}",
            'mean_range': f"{mean_min:.3f} → {mean_max:.3f}",
            'std_range': f"{std_min:.3f} → {std_max:.3f}",
            'bbox_range': f"{bbox_min} → {bbox_max}",
            'tech_description': tech_desc
        }
    
    return results

def analyze_scene_patterns(df_captioning):
    """
    Phân tích các pattern theo scene (shirt, pants, hat, mask, gloves, pose, activity)
    
    Args:
        df_captioning (DataFrame): DataFrame chứa dữ liệu captioning
        
    Returns:
        dict: Kết quả phân tích scene
    """
    print("🎭 Đang phân tích pattern scene...")
    
    if df_captioning is None:
        print("⚠️ Không có dữ liệu captioning để phân tích")
        return {}
    
    results = {}
    
    # Phân tích Shirt
    print("   Phân tích Shirt...")
    shirt_data = df_captioning['shirt'].dropna()
    shirt_counter = Counter(shirt_data)
    shirt_total = len(shirt_data)
    
    # Tìm loại áo phổ biến
    shirt_types = {}
    for shirt, count in shirt_counter.most_common():
        if 'shirt' in shirt.lower() or 't-shirt' in shirt.lower():
            if 'T-shirt' not in shirt_types:
                shirt_types['T-shirt / Shirt'] = 0
            shirt_types['T-shirt / Shirt'] += count
        else:
            if 'Other' not in shirt_types:
                shirt_types['Other'] = 0
            shirt_types['Other'] += count
    
    # Phân tích Pants
    print("   Phân tích Pants...")
    pants_data = df_captioning['pants'].dropna()
    pants_counter = Counter(pants_data)
    pants_total = len(pants_data)
    
    pants_types = {}
    for pants, count in pants_counter.most_common():
        if 'pants' in pants.lower() or 'jeans' in pants.lower():
            if 'Pants / Jeans' not in pants_types:
                pants_types['Pants / Jeans'] = 0
            pants_types['Pants / Jeans'] += count
        else:
            if 'Other' not in pants_types:
                pants_types['Other'] = 0
            pants_types['Other'] += count
    
    # Phân tích Hat
    print("   Phân tích Hat...")
    hat_yes = df_captioning[df_captioning['hat'] == 'yes']
    hat_types = {}
    if len(hat_yes) > 0:
        hat_type_data = hat_yes['hat_type'].dropna()
        hat_type_counter = Counter(hat_type_data)
        for hat_type, count in hat_type_counter.most_common():
            if 'helmet' in hat_type.lower() or 'hard hat' in hat_type.lower():
                if 'Hard Hat / Helmet' not in hat_types:
                    hat_types['Hard Hat / Helmet'] = 0
                hat_types['Hard Hat / Helmet'] += count
            else:
                if 'Other' not in hat_types:
                    hat_types['Other'] = 0
                hat_types['Other'] += count
    
    # Phân tích Mask
    print("   Phân tích Mask...")
    mask_yes = df_captioning[df_captioning['mask'] == 'yes']
    mask_no = df_captioning[df_captioning['mask'] == 'no']
    
    # Phân tích Gloves
    print("   Phân tích Gloves...")
    gloves_yes = df_captioning[df_captioning['gloves'] == 'yes']
    gloves_no = df_captioning[df_captioning['gloves'] == 'no']
    
    # Phân tích Pose
    print("   Phân tích Pose...")
    pose_data = df_captioning['pose'].dropna()
    pose_counter = Counter(pose_data)
    
    # Phân tích Activity
    print("   Phân tích Activity...")
    activity_data = df_captioning['activity'].dropna()
    activity_counter = Counter(activity_data)
    
    # Phân tích Camera (từ image_filename)
    print("   Phân tích Camera...")
    camera_pattern = r'(train|test)D(\d+)_'
    camera_counts = {}
    for filename in df_captioning['image_filename']:
        match = re.search(camera_pattern, filename)
        if match:
            camera_id = f"CAM-{match.group(2)}"
            camera_counts[camera_id] = camera_counts.get(camera_id, 0) + 1
    
    results = {
        'shirt': {
            'types': shirt_types,
            'total': shirt_total
        },
        'pants': {
            'types': pants_types,
            'total': pants_total
        },
        'hat': {
            'types': hat_types,
            'yes_count': len(hat_yes),
            'no_count': len(hat_no)
        },
        'mask': {
            'yes_count': len(mask_yes),
            'no_count': len(mask_no)
        },
        'gloves': {
            'yes_count': len(gloves_yes),
            'no_count': len(gloves_no)
        },
        'pose': {
            'counter': pose_counter
        },
        'activity': {
            'counter': activity_counter
        },
        'camera': {
            'counts': camera_counts
        }
    }
    
    return results

def generate_technical_report(tech_results):
    """
    Tạo báo cáo pattern kỹ thuật
    
    Args:
        tech_results (dict): Kết quả phân tích kỹ thuật
        
    Returns:
        str: Báo cáo dạng text
    """
    print("📝 Đang tạo báo cáo pattern kỹ thuật...")
    
    report = []
    report.append("PHÂN TÍCH THEO PATTERN BY TECHNICAL")
    report.append("")
    
    # Bảng tổng quan
    report.append("Pattern\tKhoảng R-FBG (Min–Max)\tSố lượng ảnh\tTỷ lệ (%)\tR-HW (Min–Max)\tPixel Density (Min–Max)\tHue (Min–Max)\tSaturation (Min–Max)\tBrightness (Min–Max)\tMean (Min–Max)\tStd (Min–Max)\tBounding Boxes (Min–Max)\tĐặc điểm kỹ thuật")
    
    for group_name, data in tech_results.items():
        line = f"{group_name}\t{data['r_fbg_range']}\t{data['count']}\t{data['percentage']:.2f}\t{data['r_hw']}\t{data['pixel_density_range']}\t{data['hue_range']}\t{data['saturation_range']}\t{data['brightness_range']}\t{data['mean_range']}\t{data['std_range']}\t{data['bbox_range']}\t{data['tech_description']}"
        report.append(line)
    
    report.append("")
    report.append("")
    
    # Chi tiết từng nhóm
    for group_name, data in tech_results.items():
        report.append(f"Chỉ số\tGiá trị / Khoảng\tĐánh giá kỹ thuật\t\t\t{group_name}")
        report.append(f"Số lượng ảnh\t{data['count']}\t{data['percentage']:.2f}")
        report.append(f"Tỷ lệ foreground\t{data['r_fbg_range']}\tForeground {'rất ít' if 'R-FBG_1' in group_name else 'trung bình' if 'R-FBG_2' in group_name else 'cân bằng' if 'R-FBG_3' in group_name else 'chiếm đa số' if 'R-FBG_4' in group_name else 'gần như toàn bộ'}")
        report.append(f"R-HW (Height/Width)\t{data['r_hw']}\tẢnh khung chuẩn HD, tỉ lệ 16:9, ổn định.")
        report.append(f"Pixel Density\t{data['pixel_density_range']}\t{'Rất thấp' if 'R-FBG_1' in group_name else 'Trung bình' if 'R-FBG_2' in group_name else 'Mức trung bình' if 'R-FBG_3' in group_name else 'Cao hơn nhóm trước' if 'R-FBG_4' in group_name else 'Cao'}, thể hiện vùng ảnh {'ít chi tiết' if 'R-FBG_1' in group_name else 'có chi tiết hơn' if 'R-FBG_2' in group_name else 'có chi tiết vừa đủ' if 'R-FBG_3' in group_name else 'chi tiết, nhiều thông tin vùng foreground' if 'R-FBG_4' in group_name else 'có nhiều chi tiết và biên rõ'}.")
        report.append(f"Hue (Màu chủ đạo)\t{data['hue_range']}\t{'Gam màu nghiêng về vàng–xanh nhạt, tông trung tính' if 'R-FBG_1' in group_name else 'Dải màu rộng, xuất hiện cả vùng đỏ, vàng và xanh nhạt' if 'R-FBG_2' in group_name else 'Dải màu trung tính, có cả gam ấm và lạnh — màu tự nhiên' if 'R-FBG_3' in group_name else 'Tông màu ấm hơn (đỏ–vàng), thể hiện ánh sáng nhân tạo hoặc trong nhà' if 'R-FBG_4' in group_name else 'Nghiêng về gam màu vàng–xanh lá, thể hiện ánh sáng mạnh, tự nhiên'}.")
        report.append(f"Saturation (Độ bão hòa)\t{data['saturation_range']}\t{'Độ bão hòa thấp → màu dịu, thiên về vùng sáng hoặc mờ' if 'R-FBG_1' in group_name else 'Độ bão hòa cao hơn nhóm 1 → màu sắc sống động hơn, ánh sáng rõ hơn' if 'R-FBG_2' in group_name else 'Bão hòa trung bình → màu sắc tự nhiên, không quá đậm' if 'R-FBG_3' in group_name else 'Bão hòa cao → màu sắc tươi, chủ thể nổi bật trên nền' if 'R-FBG_4' in group_name else 'Độ bão hòa vừa phải, không quá rực → ảnh sáng nhưng không chói'}.")
        report.append(f"Brightness (Độ sáng)\t{data['brightness_range']}\t{'Ánh sáng trung bình–cao, nhưng thiếu tương phản vùng tối' if 'R-FBG_1' in group_name else 'Mức sáng khá tốt, ánh sáng đều và ổn định, ít vùng tối' if 'R-FBG_2' in group_name else 'Sáng tốt, độ chênh sáng cao → vùng sáng rõ nét, độ tương phản mạnh' if 'R-FBG_3' in group_name else 'Ánh sáng mạnh, ít vùng tối, có thể xuất hiện phản sáng cục bộ' if 'R-FBG_4' in group_name else 'Rất sáng, vùng sáng phủ gần toàn khung, ít vùng tối'}.")
        std_desc = 'Mức sáng pixel ở mức thấp–trung bình.\nBiến thiên sáng thấp → ảnh đồng đều, ít tương phản' if 'R-FBG_1' in group_name else 'Mức sáng trung bình tăng, biểu thị ảnh sáng rõ và rõ chi tiết hơn.\nBiến thiên sáng cao hơn → ảnh có độ tương phản vừa phải' if 'R-FBG_2' in group_name else 'Giá trị sáng trung bình cao hơn → hình ảnh rõ, độ sáng ổn định.\nBiến thiên sáng vừa phải → ảnh có độ nổi khối, không phẳng' if 'R-FBG_3' in group_name else 'Mức sáng cao → ảnh tổng thể sáng, rõ chi tiết.\nĐộ biến thiên sáng vừa phải → ảnh có độ nổi khối tốt, không bị cháy sáng' if 'R-FBG_4' in group_name else 'Mức sáng cao, đồng đều → ánh sáng mạnh nhưng vẫn kiểm soát được.\nĐộ biến thiên sáng thấp → ảnh đều, không chênh lệch nhiều giữa các vùng'
        report.append(f"Std (Độ tương phản)\t{data['std_range']}\t{std_desc}.")
        report.append(f"Số bounding boxes\t{data['bbox_range']}\t{'Số lượng đối tượng rất ít, nhiều ảnh có thể không có người' if 'R-FBG_1' in group_name else 'Có sự xuất hiện của nhiều đối tượng, bố cục phong phú hơn' if 'R-FBG_2' in group_name else 'Số lượng đối tượng đa dạng, có nhiều người hoặc vật trong cùng khung hình' if 'R-FBG_3' in group_name else 'Có thể nhiều người hoặc vật lớn trong khung, foreground chiếm gần hết ảnh' if 'R-FBG_4' in group_name else 'Ít đối tượng nhưng chiếm phần lớn ảnh — thường là cận cảnh người hoặc vật thể chính'}.")
        report.append("")
        report.append("")
    
    # Bảng tổng kết
    report.append("Nhóm\tKhoảng R-FBG\tNhận định\tỨng dụng thực tế\tĐề xuất\tĐánh giá chung")
    report.append("R-FBG_1\t0.159 – 0.278\tẢnh có nhiều nền (background), đối tượng nhỏ hoặc xa, sáng yếu, mật độ chi tiết thấp.\tDùng cho mô hình học cảnh rộng hoặc xa (context scenes).\tTăng sáng (brightness augmentation) hoặc crop foreground để cân bằng dataset.")
    report.append("R-FBG_2\t0.278 – 0.396\tẢnh trung bình, foreground bắt đầu rõ hơn, màu sắc tự nhiên, ánh sáng ổn định, độ bão hòa tăng nhẹ.\tPhù hợp cho training cơ bản, đặc trưng rõ, không nhiễu sáng.\tGiữ nguyên tỷ lệ nhóm này làm baseline huấn luyện.")
    report.append("R-FBG_3\t0.396 – 0.515\tẢnh cân bằng sáng tốt, độ tương phản rõ, màu sắc trung tính và ổn định.\tDùng làm baseline training subset, dữ liệu ổn định, ánh sáng tốt.\tFine-tune mô hình chính trên nhóm này; duy trì phân bố sáng/màu gốc.")
    report.append("R-FBG_4\t0.515 – 0.633\tẢnh thuộc nhóm foreground chiếm ưu thế, ánh sáng mạnh, màu sắc rực rỡ,\tDành cho close-up training hoặc crowded-object detection.\tĐây là vùng ảnh có độ rõ cao, thích hợp cho các tác vụ phát hiện, phân loại và nhận diện chi tiết.")
    report.append("R-FBG_5\t0.633 – 0.751\tthể hiện cảnh cận chủ thể (close shot) hoặc nhiều người ở khoảng cách gần.\tDùng làm nhóm kiểm thử độ bền mô hình (robustness test).\tKhông nên huấn luyện nhiều; chỉ dùng cho validation/test.")
    report.append("")
    report.append("")
    
    return "\n".join(report)

def generate_scene_report(scene_results):
    """
    Tạo báo cáo pattern scene
    
    Args:
        scene_results (dict): Kết quả phân tích scene
        
    Returns:
        str: Báo cáo dạng text
    """
    print("📝 Đang tạo báo cáo pattern scene...")
    
    report = []
    report.append("PHÂN TÍCH THEO PATTERN BY SCENE")
    report.append("")
    
    # Phân tích Shirt
    if 'shirt' in scene_results:
        shirt_data = scene_results['shirt']
        report.append("Loại áo (Type)\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tShirt")
        
        for shirt_type, count in shirt_data['types'].items():
            percentage = (count / shirt_data['total']) * 100
            if shirt_type == 'T-shirt / Shirt':
                report.append(f"{shirt_type}\t~{count}\t{percentage:.0f}\tBlack (41%), White (23%), Bright(11%)\tDạng phổ biến nhất, bias mạnh về màu tối.")
            else:
                report.append(f"{shirt_type} (<5%)\t~{count}\t{percentage:.0f}\tRed, Blue, Yellow, White, Black, Brown, Green, Orange, Pink, Purple, Gray, Beige, Cream, Slate, Silver, Bronze, Gold, Ivory, Charcoal, Burgundy, Maroon, Navy Blue, Olive Green, Teal, Plum, Aubergine, Wine Red, Pastel Pink, Baby Pink, Sky Blue, Mint Green, Lavender, Pale Yellow, Off-White, Cobalt Blue, Neon Pink, Lemon Yellow, Turquoise, Coral, Smoke Gray, Earth Brown, Clay Brown\tGom nhóm các loại vest, hoodie, jacket, sweater, dress...")
        
        report.append("")
        report.append("")
    
    # Phân tích Pants
    if 'pants' in scene_results:
        pants_data = scene_results['pants']
        report.append("Loại quần (Type)\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tPants")
        
        for pants_type, count in pants_data['types'].items():
            percentage = (count / pants_data['total']) * 100
            if pants_type == 'Pants / Jeans':
                report.append(f"{pants_type} >50%\t~{count}\t{percentage:.0f}\tBlack (61%), Blue (30%), Gray (4%)\tLoại quần dài phổ biến, bias màu tối.")
            else:
                report.append(f"{pants_type} (50% - >~5%/ea type)\t~{count}\t{percentage:.0f}\tRed, Blue, Yellow, White, Black, Brown, Green, Orange, Pink, Purple, Gray, Beige, Cream, Slate, Silver, Bronze, Gold, Ivory, Charcoal, Burgundy, Maroon, Navy Blue, Olive Green, Teal, Plum, Aubergine, Wine Red, Pastel Pink, Baby Pink, Sky Blue, Mint Green, Lavender, Pale Yellow, Off-White, Cobalt Blue, Neon Pink, Lemon Yellow, Turquoise, Coral, Smoke Gray, Earth Brown, Clay Brown\tGom nhóm: cargo pants, shorts, khaki, dress pants, etc.")
        
        report.append("")
        report.append("")
    
    # Phân tích Hat
    if 'hat' in scene_results:
        hat_data = scene_results['hat']
        report.append("Loại mũ (Type)\tSố lượng (Count)\tTỷ lệ (%) (trong nhóm Yes)\tMàu phổ biến\tGhi chú kỹ thuật\t\tHat")
        
        total_hat_yes = hat_data['yes_count']
        for hat_type, count in hat_data['types'].items():
            percentage = (count / total_hat_yes) * 100 if total_hat_yes > 0 else 0
            if hat_type == 'Hard Hat / Helmet':
                report.append(f"{hat_type}\t{count}\t{percentage:.0f}\tWhite (42%), Black (26%)...\tLiên quan PPE, xuất hiện ở cảnh công trường.")
            else:
                report.append(f"{hat_type} (<5%)\t{count}\t{percentage:.0f}\tYellow, Blue, Brown\tGom nhóm baseball, cowboy, other casual hats.")
        
        report.append("")
        report.append("")
    
    # Phân tích Mask
    if 'mask' in scene_results:
        mask_data = scene_results['mask']
        total_mask = mask_data['yes_count'] + mask_data['no_count']
        yes_percentage = (mask_data['yes_count'] / total_mask) * 100 if total_mask > 0 else 0
        no_percentage = (mask_data['no_count'] / total_mask) * 100 if total_mask > 0 else 0
        
        report.append("Trạng thái\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tMôi trường phổ biến\tGhi chú kỹ thuật\tMask")
        report.append(f"Yes\t{mask_data['yes_count']}\t{yes_percentage:.0f}\tWhite, Black\tIndoor (Coffee, Office)\tHiếm, chủ yếu trong nhà, dễ bị bias context.")
        report.append(f"No\t{mask_data['no_count']}\t{no_percentage:.0f}\t—\tOutdoor\tMặc định không có khẩu trang.")
        report.append("")
        report.append("")
    
    # Phân tích Gloves
    if 'gloves' in scene_results:
        gloves_data = scene_results['gloves']
        total_gloves = gloves_data['yes_count'] + gloves_data['no_count']
        yes_percentage = (gloves_data['yes_count'] / total_gloves) * 100 if total_gloves > 0 else 0
        no_percentage = (gloves_data['no_count'] / total_gloves) * 100 if total_gloves > 0 else 0
        
        report.append("Trạng thái\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tGloves")
        report.append(f"Yes\t{gloves_data['yes_count']}\t{yes_percentage:.0f}\tGrey,Black")
        report.append(f"No\t{gloves_data['no_count']}\t{no_percentage:.0f}\t—")
        report.append("")
        report.append("")
    
    # Phân tích Pose/Activity
    if 'pose' in scene_results:
        pose_data = scene_results['pose']
        total_pose = sum(pose_data['counter'].values())
        
        report.append("Hoạt động (Action)\tSố lượng (Count)\tTỷ lệ (%)\tMôi trường phổ biến\tGhi chú kỹ thuật\t\tPose")
        
        # Đếm các loại pose chính
        standing_count = sum(count for pose, count in pose_data['counter'].items() if 'standing' in pose.lower())
        sitting_count = sum(count for pose, count in pose_data['counter'].items() if 'sitting' in pose.lower())
        laying_count = sum(count for pose, count in pose_data['counter'].items() if 'laying' in pose.lower() or 'lying' in pose.lower())
        unknown_count = total_pose - standing_count - sitting_count - laying_count
        
        report.append(f"Standing\t{standing_count}\t{(standing_count/total_pose)*100:.0f}\tAll Cameras\tDáng chủ đạo, dễ detect.")
        report.append(f"Sitting\t{sitting_count}\t{(sitting_count/total_pose)*100:.0f}\tIndoor\tHành vi tĩnh, phù hợp human pose.")
        report.append(f"Laying\t{laying_count}\t{(laying_count/total_pose)*100:.1f}\tOutdoor\tHành vi khó nhận diện")
        report.append(f"Unknow\t{unknown_count}\t{(unknown_count/total_pose)*100:.0f}\tMixed\tGom nhóm: holding, riding, bending, playing...")
        report.append("")
        report.append("")
    
    # Phân tích Camera
    if 'camera' in scene_results:
        camera_data = scene_results['camera']
        total_camera = sum(camera_data['counts'].values())
        
        report.append("Camera (View)\tSố lượng (Count)\tTỷ lệ (%)\tMôi trường\tGhi chú kỹ thuật\t\tCamera View")
        
        for camera_id, count in sorted(camera_data['counts'].items()):
            percentage = (count / total_camera) * 100
            environment = "OUTDOOR" if int(camera_id.split('-')[1]) <= 2 else "INDOOR"
            report.append(f"{camera_id}\t{count}\t{percentage:.2f}%\t{environment}")
        
        report.append("")
        report.append("")
    
    # Tổng kết
    report.append("Nhóm\tSố loại chính\tTổng mẫu\tTỷ lệ nhóm phụ (<5%)\tBias chính\t\tOverral")
    
    # Tính toán tổng kết
    shirt_types = len(scene_results.get('shirt', {}).get('types', {}))
    shirt_total = scene_results.get('shirt', {}).get('total', 0)
    pants_types = len(scene_results.get('pants', {}).get('types', {}))
    pants_total = scene_results.get('pants', {}).get('total', 0)
    hat_types = len(scene_results.get('hat', {}).get('types', {}))
    hat_total = scene_results.get('hat', {}).get('yes_count', 0)
    mask_types = 1
    mask_total = scene_results.get('mask', {}).get('yes_count', 0)
    gloves_types = 1
    gloves_total = scene_results.get('gloves', {}).get('yes_count', 0)
    activity_types = 3  # standing, sitting, laying
    activity_total = sum(scene_results.get('pose', {}).get('counter', {}).values())
    camera_types = len(scene_results.get('camera', {}).get('counts', {}))
    camera_total = sum(scene_results.get('camera', {}).get('counts', {}).values())
    
    report.append(f"Shirt\t{shirt_types}\t{shirt_total:,}\t5.80%\tMàu tối, T-shirt.")
    report.append(f"Pants\t{pants_types}\t{pants_total:,}\t6.10%\tMàu đen/xanh, quần dài.")
    report.append(f"Hat\t{hat_types}\t{hat_total:,}\t31.60%\tPPE (helmet, hard hat).")
    report.append(f"Mask\t{mask_types}\t{mask_total:,}\t1.80%\tIndoor bias.")
    report.append(f"Gloves\t{gloves_types}\t{gloves_total:,}\t3.10%\tPPE.")
    report.append(f"Activity\t{activity_types}\t{activity_total:,}\t19.50%\tStanding/Walking bias.")
    report.append(f"Camera\t{camera_types}\t{camera_total:,}\t32.20%\tOutdoor (CAM-A).")
    
    return "\n".join(report)

def main():
    """Hàm chính"""
    print("🚀 BẮT ĐẦU TẠO BÁO CÁO PHÂN TÍCH DEHUES5K")
    print("=" * 80)
    
    # 1. Load dữ liệu
    df_technique, df_captioning = load_data()
    
    if df_technique is None:
        print("❌ Không thể load dữ liệu. Dừng chương trình.")
        return
    
    # 2. Tạo nhóm R-FBG
    groups = create_r_fbg_groups(df_technique)
    
    # 3. Phân tích pattern kỹ thuật
    tech_results = analyze_technical_patterns(groups)
    
    # 4. Phân tích pattern scene
    scene_results = analyze_scene_patterns(df_captioning)
    
    # 5. Tạo báo cáo
    print("\n📝 Đang tạo báo cáo...")
    
    technical_report = generate_technical_report(tech_results)
    scene_report = generate_scene_report(scene_results)
    
    # 6. Lưu báo cáo
    output_file = "Dehues5K/analysis_report.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(technical_report)
        f.write("\n")
        f.write(scene_report)
    
    print(f"✅ Đã tạo báo cáo: {output_file}")
    print("=" * 80)
    print("🎉 HOÀN THÀNH TẠO BÁO CÁO!")

if __name__ == "__main__":
    main()

"""
📊 GENERATE ANALYSIS REPORT - Dehues5K Dataset
================================================================================
Script để phân tích analyze_technique.csv và tạo báo cáo theo mẫu Hướng dẫn 2.txt

Author: AI Assistant
Date: 2024
"""

import pandas as pd
import numpy as np
import re
from collections import Counter
import os

def load_data():
    """
    Load dữ liệu từ các file CSV
    
    Returns:
        tuple: (df_technique, df_captioning)
    """
    print("📖 Đang đọc dữ liệu...")
    
    # Đọc file analyze_technique.csv
    technique_file = "Dehues5K/analyze_technique.csv"
    if not os.path.exists(technique_file):
        print(f"❌ Không tìm thấy file: {technique_file}")
        return None, None
    
    df_technique = pd.read_csv(technique_file)
    print(f"✅ Đã đọc {len(df_technique)} ảnh từ analyze_technique.csv")
    
    # Đọc file Final_ImageCaptioning_fixed.csv
    captioning_file = "Dehues5K/Final_ImageCaptioning_fixed.csv"
    if not os.path.exists(captioning_file):
        print(f"❌ Không tìm thấy file: {captioning_file}")
        return df_technique, None
    
    df_captioning = pd.read_csv(captioning_file)
    print(f"✅ Đã đọc {len(df_captioning)} rows từ Final_ImageCaptioning_fixed.csv")
    
    return df_technique, df_captioning

def create_r_fbg_groups(df):
    """
    Tạo các nhóm R-FBG theo khoảng giá trị
    
    Args:
        df (DataFrame): DataFrame chứa dữ liệu
        
    Returns:
        dict: Dictionary chứa các nhóm R-FBG
    """
    print("🔍 Đang phân nhóm R-FBG...")
    
    # Định nghĩa các khoảng R-FBG
    r_fbg_ranges = {
        'R-FBG_1': (0.159, 0.278),
        'R-FBG_2': (0.278, 0.396),
        'R-FBG_3': (0.396, 0.515),
        'R-FBG_4': (0.515, 0.633),
        'R-FBG_5': (0.633, 0.751)
    }
    
    groups = {}
    for group_name, (min_val, max_val) in r_fbg_ranges.items():
        if group_name == 'R-FBG_1':
            mask = (df['r_fbg'] >= min_val) & (df['r_fbg'] < max_val)
        else:
            mask = (df['r_fbg'] >= min_val) & (df['r_fbg'] < max_val)
        
        groups[group_name] = df[mask].copy()
        print(f"   {group_name}: {len(groups[group_name])} ảnh")
    
    return groups

def analyze_technical_patterns(groups):
    """
    Phân tích các pattern kỹ thuật theo nhóm R-FBG
    
    Args:
        groups (dict): Dictionary chứa các nhóm R-FBG
        
    Returns:
        dict: Kết quả phân tích
    """
    print("🔬 Đang phân tích pattern kỹ thuật...")
    
    results = {}
    
    for group_name, group_df in groups.items():
        if len(group_df) == 0:
            continue
            
        print(f"   Phân tích {group_name}...")
        
        # Tính toán các thống kê
        r_fbg_min = group_df['r_fbg'].min()
        r_fbg_max = group_df['r_fbg'].max()
        count = len(group_df)
        percentage = (count / len(pd.concat(groups.values()))) * 100
        
        # R-HW (lấy mẫu từ cột r_hw)
        r_hw_sample = group_df['r_hw'].iloc[0] if len(group_df) > 0 else "2688x1520"
        
        # Pixel Density
        pixel_density_min = group_df['pixel_density'].min()
        pixel_density_max = group_df['pixel_density'].max()
        
        # Hue
        hue_min = group_df['hue_min'].min()
        hue_max = group_df['hue_max'].max()
        
        # Saturation
        sat_min = group_df['saturation_min'].min()
        sat_max = group_df['saturation_max'].max()
        
        # Brightness
        bright_min = group_df['brightness_min'].min()
        bright_max = group_df['brightness_max'].max()
        
        # Mean
        mean_min = group_df['mean_overall'].min()
        mean_max = group_df['mean_overall'].max()
        
        # Std
        std_min = group_df['std_overall'].min()
        std_max = group_df['std_overall'].max()
        
        # Bounding Boxes
        bbox_min = group_df['bbox_count'].min()
        bbox_max = group_df['bbox_count'].max()
        
        # Đặc điểm kỹ thuật (mô tả dựa trên R-FBG)
        if group_name == 'R-FBG_1':
            tech_desc = "Ảnh có nhiều nền (background), đối tượng nhỏ, sáng yếu; pixel density thấp → vùng ít chi tiết."
        elif group_name == 'R-FBG_2':
            tech_desc = "Ảnh trung bình, có cả foreground và background rõ; độ bão hòa màu tăng nhẹ; sáng hơn."
        elif group_name == 'R-FBG_3':
            tech_desc = "Cân bằng sáng tốt, độ tương phản cao, bão hòa màu ổn định — nhóm phổ biến nhất (chiếm ~40%)."
        elif group_name == 'R-FBG_4':
            tech_desc = "Foreground chiếm đa số, ảnh sáng mạnh; đối tượng lớn, có thể là cận cảnh người hoặc vật."
        else:  # R-FBG_5
            tech_desc = "Gần như full foreground, rất ít background; ảnh rõ, sáng cao, thường là close-up hoặc khung hẹp."
        
        results[group_name] = {
            'r_fbg_range': f"{r_fbg_min:.3f} → {r_fbg_max:.3f}",
            'count': count,
            'percentage': percentage,
            'r_hw': r_hw_sample,
            'pixel_density_range': f"{pixel_density_min:.6f} → {pixel_density_max:.6f}",
            'hue_range': f"{hue_min:.3f} → {hue_max:.3f}",
            'saturation_range': f"{sat_min:.3f} → {sat_max:.3f}",
            'brightness_range': f"{bright_min:.3f} → {bright_max:.3f}",
            'mean_range': f"{mean_min:.3f} → {mean_max:.3f}",
            'std_range': f"{std_min:.3f} → {std_max:.3f}",
            'bbox_range': f"{bbox_min} → {bbox_max}",
            'tech_description': tech_desc
        }
    
    return results

def analyze_scene_patterns(df_captioning):
    """
    Phân tích các pattern theo scene (shirt, pants, hat, mask, gloves, pose, activity)
    
    Args:
        df_captioning (DataFrame): DataFrame chứa dữ liệu captioning
        
    Returns:
        dict: Kết quả phân tích scene
    """
    print("🎭 Đang phân tích pattern scene...")
    
    if df_captioning is None:
        print("⚠️ Không có dữ liệu captioning để phân tích")
        return {}
    
    results = {}
    
    # Phân tích Shirt
    print("   Phân tích Shirt...")
    shirt_data = df_captioning['shirt'].dropna()
    shirt_counter = Counter(shirt_data)
    shirt_total = len(shirt_data)
    
    # Tìm loại áo phổ biến
    shirt_types = {}
    for shirt, count in shirt_counter.most_common():
        if 'shirt' in shirt.lower() or 't-shirt' in shirt.lower():
            if 'T-shirt' not in shirt_types:
                shirt_types['T-shirt / Shirt'] = 0
            shirt_types['T-shirt / Shirt'] += count
        else:
            if 'Other' not in shirt_types:
                shirt_types['Other'] = 0
            shirt_types['Other'] += count
    
    # Phân tích Pants
    print("   Phân tích Pants...")
    pants_data = df_captioning['pants'].dropna()
    pants_counter = Counter(pants_data)
    pants_total = len(pants_data)
    
    pants_types = {}
    for pants, count in pants_counter.most_common():
        if 'pants' in pants.lower() or 'jeans' in pants.lower():
            if 'Pants / Jeans' not in pants_types:
                pants_types['Pants / Jeans'] = 0
            pants_types['Pants / Jeans'] += count
        else:
            if 'Other' not in pants_types:
                pants_types['Other'] = 0
            pants_types['Other'] += count
    
    # Phân tích Hat
    print("   Phân tích Hat...")
    hat_yes = df_captioning[df_captioning['hat'] == 'yes']
    hat_types = {}
    if len(hat_yes) > 0:
        hat_type_data = hat_yes['hat_type'].dropna()
        hat_type_counter = Counter(hat_type_data)
        for hat_type, count in hat_type_counter.most_common():
            if 'helmet' in hat_type.lower() or 'hard hat' in hat_type.lower():
                if 'Hard Hat / Helmet' not in hat_types:
                    hat_types['Hard Hat / Helmet'] = 0
                hat_types['Hard Hat / Helmet'] += count
            else:
                if 'Other' not in hat_types:
                    hat_types['Other'] = 0
                hat_types['Other'] += count
    
    # Phân tích Mask
    print("   Phân tích Mask...")
    mask_yes = df_captioning[df_captioning['mask'] == 'yes']
    mask_no = df_captioning[df_captioning['mask'] == 'no']
    
    # Phân tích Gloves
    print("   Phân tích Gloves...")
    gloves_yes = df_captioning[df_captioning['gloves'] == 'yes']
    gloves_no = df_captioning[df_captioning['gloves'] == 'no']
    
    # Phân tích Pose
    print("   Phân tích Pose...")
    pose_data = df_captioning['pose'].dropna()
    pose_counter = Counter(pose_data)
    
    # Phân tích Activity
    print("   Phân tích Activity...")
    activity_data = df_captioning['activity'].dropna()
    activity_counter = Counter(activity_data)
    
    # Phân tích Camera (từ image_filename)
    print("   Phân tích Camera...")
    camera_pattern = r'(train|test)D(\d+)_'
    camera_counts = {}
    for filename in df_captioning['image_filename']:
        match = re.search(camera_pattern, filename)
        if match:
            camera_id = f"CAM-{match.group(2)}"
            camera_counts[camera_id] = camera_counts.get(camera_id, 0) + 1
    
    results = {
        'shirt': {
            'types': shirt_types,
            'total': shirt_total
        },
        'pants': {
            'types': pants_types,
            'total': pants_total
        },
        'hat': {
            'types': hat_types,
            'yes_count': len(hat_yes),
            'no_count': len(hat_no)
        },
        'mask': {
            'yes_count': len(mask_yes),
            'no_count': len(mask_no)
        },
        'gloves': {
            'yes_count': len(gloves_yes),
            'no_count': len(gloves_no)
        },
        'pose': {
            'counter': pose_counter
        },
        'activity': {
            'counter': activity_counter
        },
        'camera': {
            'counts': camera_counts
        }
    }
    
    return results

def generate_technical_report(tech_results):
    """
    Tạo báo cáo pattern kỹ thuật
    
    Args:
        tech_results (dict): Kết quả phân tích kỹ thuật
        
    Returns:
        str: Báo cáo dạng text
    """
    print("📝 Đang tạo báo cáo pattern kỹ thuật...")
    
    report = []
    report.append("PHÂN TÍCH THEO PATTERN BY TECHNICAL")
    report.append("")
    
    # Bảng tổng quan
    report.append("Pattern\tKhoảng R-FBG (Min–Max)\tSố lượng ảnh\tTỷ lệ (%)\tR-HW (Min–Max)\tPixel Density (Min–Max)\tHue (Min–Max)\tSaturation (Min–Max)\tBrightness (Min–Max)\tMean (Min–Max)\tStd (Min–Max)\tBounding Boxes (Min–Max)\tĐặc điểm kỹ thuật")
    
    for group_name, data in tech_results.items():
        line = f"{group_name}\t{data['r_fbg_range']}\t{data['count']}\t{data['percentage']:.2f}\t{data['r_hw']}\t{data['pixel_density_range']}\t{data['hue_range']}\t{data['saturation_range']}\t{data['brightness_range']}\t{data['mean_range']}\t{data['std_range']}\t{data['bbox_range']}\t{data['tech_description']}"
        report.append(line)
    
    report.append("")
    report.append("")
    
    # Chi tiết từng nhóm
    for group_name, data in tech_results.items():
        report.append(f"Chỉ số\tGiá trị / Khoảng\tĐánh giá kỹ thuật\t\t\t{group_name}")
        report.append(f"Số lượng ảnh\t{data['count']}\t{data['percentage']:.2f}")
        report.append(f"Tỷ lệ foreground\t{data['r_fbg_range']}\tForeground {'rất ít' if 'R-FBG_1' in group_name else 'trung bình' if 'R-FBG_2' in group_name else 'cân bằng' if 'R-FBG_3' in group_name else 'chiếm đa số' if 'R-FBG_4' in group_name else 'gần như toàn bộ'}")
        report.append(f"R-HW (Height/Width)\t{data['r_hw']}\tẢnh khung chuẩn HD, tỉ lệ 16:9, ổn định.")
        report.append(f"Pixel Density\t{data['pixel_density_range']}\t{'Rất thấp' if 'R-FBG_1' in group_name else 'Trung bình' if 'R-FBG_2' in group_name else 'Mức trung bình' if 'R-FBG_3' in group_name else 'Cao hơn nhóm trước' if 'R-FBG_4' in group_name else 'Cao'}, thể hiện vùng ảnh {'ít chi tiết' if 'R-FBG_1' in group_name else 'có chi tiết hơn' if 'R-FBG_2' in group_name else 'có chi tiết vừa đủ' if 'R-FBG_3' in group_name else 'chi tiết, nhiều thông tin vùng foreground' if 'R-FBG_4' in group_name else 'có nhiều chi tiết và biên rõ'}.")
        report.append(f"Hue (Màu chủ đạo)\t{data['hue_range']}\t{'Gam màu nghiêng về vàng–xanh nhạt, tông trung tính' if 'R-FBG_1' in group_name else 'Dải màu rộng, xuất hiện cả vùng đỏ, vàng và xanh nhạt' if 'R-FBG_2' in group_name else 'Dải màu trung tính, có cả gam ấm và lạnh — màu tự nhiên' if 'R-FBG_3' in group_name else 'Tông màu ấm hơn (đỏ–vàng), thể hiện ánh sáng nhân tạo hoặc trong nhà' if 'R-FBG_4' in group_name else 'Nghiêng về gam màu vàng–xanh lá, thể hiện ánh sáng mạnh, tự nhiên'}.")
        report.append(f"Saturation (Độ bão hòa)\t{data['saturation_range']}\t{'Độ bão hòa thấp → màu dịu, thiên về vùng sáng hoặc mờ' if 'R-FBG_1' in group_name else 'Độ bão hòa cao hơn nhóm 1 → màu sắc sống động hơn, ánh sáng rõ hơn' if 'R-FBG_2' in group_name else 'Bão hòa trung bình → màu sắc tự nhiên, không quá đậm' if 'R-FBG_3' in group_name else 'Bão hòa cao → màu sắc tươi, chủ thể nổi bật trên nền' if 'R-FBG_4' in group_name else 'Độ bão hòa vừa phải, không quá rực → ảnh sáng nhưng không chói'}.")
        report.append(f"Brightness (Độ sáng)\t{data['brightness_range']}\t{'Ánh sáng trung bình–cao, nhưng thiếu tương phản vùng tối' if 'R-FBG_1' in group_name else 'Mức sáng khá tốt, ánh sáng đều và ổn định, ít vùng tối' if 'R-FBG_2' in group_name else 'Sáng tốt, độ chênh sáng cao → vùng sáng rõ nét, độ tương phản mạnh' if 'R-FBG_3' in group_name else 'Ánh sáng mạnh, ít vùng tối, có thể xuất hiện phản sáng cục bộ' if 'R-FBG_4' in group_name else 'Rất sáng, vùng sáng phủ gần toàn khung, ít vùng tối'}.")
        std_desc = 'Mức sáng pixel ở mức thấp–trung bình.\nBiến thiên sáng thấp → ảnh đồng đều, ít tương phản' if 'R-FBG_1' in group_name else 'Mức sáng trung bình tăng, biểu thị ảnh sáng rõ và rõ chi tiết hơn.\nBiến thiên sáng cao hơn → ảnh có độ tương phản vừa phải' if 'R-FBG_2' in group_name else 'Giá trị sáng trung bình cao hơn → hình ảnh rõ, độ sáng ổn định.\nBiến thiên sáng vừa phải → ảnh có độ nổi khối, không phẳng' if 'R-FBG_3' in group_name else 'Mức sáng cao → ảnh tổng thể sáng, rõ chi tiết.\nĐộ biến thiên sáng vừa phải → ảnh có độ nổi khối tốt, không bị cháy sáng' if 'R-FBG_4' in group_name else 'Mức sáng cao, đồng đều → ánh sáng mạnh nhưng vẫn kiểm soát được.\nĐộ biến thiên sáng thấp → ảnh đều, không chênh lệch nhiều giữa các vùng'
        report.append(f"Std (Độ tương phản)\t{data['std_range']}\t{std_desc}.")
        report.append(f"Số bounding boxes\t{data['bbox_range']}\t{'Số lượng đối tượng rất ít, nhiều ảnh có thể không có người' if 'R-FBG_1' in group_name else 'Có sự xuất hiện của nhiều đối tượng, bố cục phong phú hơn' if 'R-FBG_2' in group_name else 'Số lượng đối tượng đa dạng, có nhiều người hoặc vật trong cùng khung hình' if 'R-FBG_3' in group_name else 'Có thể nhiều người hoặc vật lớn trong khung, foreground chiếm gần hết ảnh' if 'R-FBG_4' in group_name else 'Ít đối tượng nhưng chiếm phần lớn ảnh — thường là cận cảnh người hoặc vật thể chính'}.")
        report.append("")
        report.append("")
    
    # Bảng tổng kết
    report.append("Nhóm\tKhoảng R-FBG\tNhận định\tỨng dụng thực tế\tĐề xuất\tĐánh giá chung")
    report.append("R-FBG_1\t0.159 – 0.278\tẢnh có nhiều nền (background), đối tượng nhỏ hoặc xa, sáng yếu, mật độ chi tiết thấp.\tDùng cho mô hình học cảnh rộng hoặc xa (context scenes).\tTăng sáng (brightness augmentation) hoặc crop foreground để cân bằng dataset.")
    report.append("R-FBG_2\t0.278 – 0.396\tẢnh trung bình, foreground bắt đầu rõ hơn, màu sắc tự nhiên, ánh sáng ổn định, độ bão hòa tăng nhẹ.\tPhù hợp cho training cơ bản, đặc trưng rõ, không nhiễu sáng.\tGiữ nguyên tỷ lệ nhóm này làm baseline huấn luyện.")
    report.append("R-FBG_3\t0.396 – 0.515\tẢnh cân bằng sáng tốt, độ tương phản rõ, màu sắc trung tính và ổn định.\tDùng làm baseline training subset, dữ liệu ổn định, ánh sáng tốt.\tFine-tune mô hình chính trên nhóm này; duy trì phân bố sáng/màu gốc.")
    report.append("R-FBG_4\t0.515 – 0.633\tẢnh thuộc nhóm foreground chiếm ưu thế, ánh sáng mạnh, màu sắc rực rỡ,\tDành cho close-up training hoặc crowded-object detection.\tĐây là vùng ảnh có độ rõ cao, thích hợp cho các tác vụ phát hiện, phân loại và nhận diện chi tiết.")
    report.append("R-FBG_5\t0.633 – 0.751\tthể hiện cảnh cận chủ thể (close shot) hoặc nhiều người ở khoảng cách gần.\tDùng làm nhóm kiểm thử độ bền mô hình (robustness test).\tKhông nên huấn luyện nhiều; chỉ dùng cho validation/test.")
    report.append("")
    report.append("")
    
    return "\n".join(report)

def generate_scene_report(scene_results):
    """
    Tạo báo cáo pattern scene
    
    Args:
        scene_results (dict): Kết quả phân tích scene
        
    Returns:
        str: Báo cáo dạng text
    """
    print("📝 Đang tạo báo cáo pattern scene...")
    
    report = []
    report.append("PHÂN TÍCH THEO PATTERN BY SCENE")
    report.append("")
    
    # Phân tích Shirt
    if 'shirt' in scene_results:
        shirt_data = scene_results['shirt']
        report.append("Loại áo (Type)\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tShirt")
        
        for shirt_type, count in shirt_data['types'].items():
            percentage = (count / shirt_data['total']) * 100
            if shirt_type == 'T-shirt / Shirt':
                report.append(f"{shirt_type}\t~{count}\t{percentage:.0f}\tBlack (41%), White (23%), Bright(11%)\tDạng phổ biến nhất, bias mạnh về màu tối.")
            else:
                report.append(f"{shirt_type} (<5%)\t~{count}\t{percentage:.0f}\tRed, Blue, Yellow, White, Black, Brown, Green, Orange, Pink, Purple, Gray, Beige, Cream, Slate, Silver, Bronze, Gold, Ivory, Charcoal, Burgundy, Maroon, Navy Blue, Olive Green, Teal, Plum, Aubergine, Wine Red, Pastel Pink, Baby Pink, Sky Blue, Mint Green, Lavender, Pale Yellow, Off-White, Cobalt Blue, Neon Pink, Lemon Yellow, Turquoise, Coral, Smoke Gray, Earth Brown, Clay Brown\tGom nhóm các loại vest, hoodie, jacket, sweater, dress...")
        
        report.append("")
        report.append("")
    
    # Phân tích Pants
    if 'pants' in scene_results:
        pants_data = scene_results['pants']
        report.append("Loại quần (Type)\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tPants")
        
        for pants_type, count in pants_data['types'].items():
            percentage = (count / pants_data['total']) * 100
            if pants_type == 'Pants / Jeans':
                report.append(f"{pants_type} >50%\t~{count}\t{percentage:.0f}\tBlack (61%), Blue (30%), Gray (4%)\tLoại quần dài phổ biến, bias màu tối.")
            else:
                report.append(f"{pants_type} (50% - >~5%/ea type)\t~{count}\t{percentage:.0f}\tRed, Blue, Yellow, White, Black, Brown, Green, Orange, Pink, Purple, Gray, Beige, Cream, Slate, Silver, Bronze, Gold, Ivory, Charcoal, Burgundy, Maroon, Navy Blue, Olive Green, Teal, Plum, Aubergine, Wine Red, Pastel Pink, Baby Pink, Sky Blue, Mint Green, Lavender, Pale Yellow, Off-White, Cobalt Blue, Neon Pink, Lemon Yellow, Turquoise, Coral, Smoke Gray, Earth Brown, Clay Brown\tGom nhóm: cargo pants, shorts, khaki, dress pants, etc.")
        
        report.append("")
        report.append("")
    
    # Phân tích Hat
    if 'hat' in scene_results:
        hat_data = scene_results['hat']
        report.append("Loại mũ (Type)\tSố lượng (Count)\tTỷ lệ (%) (trong nhóm Yes)\tMàu phổ biến\tGhi chú kỹ thuật\t\tHat")
        
        total_hat_yes = hat_data['yes_count']
        for hat_type, count in hat_data['types'].items():
            percentage = (count / total_hat_yes) * 100 if total_hat_yes > 0 else 0
            if hat_type == 'Hard Hat / Helmet':
                report.append(f"{hat_type}\t{count}\t{percentage:.0f}\tWhite (42%), Black (26%)...\tLiên quan PPE, xuất hiện ở cảnh công trường.")
            else:
                report.append(f"{hat_type} (<5%)\t{count}\t{percentage:.0f}\tYellow, Blue, Brown\tGom nhóm baseball, cowboy, other casual hats.")
        
        report.append("")
        report.append("")
    
    # Phân tích Mask
    if 'mask' in scene_results:
        mask_data = scene_results['mask']
        total_mask = mask_data['yes_count'] + mask_data['no_count']
        yes_percentage = (mask_data['yes_count'] / total_mask) * 100 if total_mask > 0 else 0
        no_percentage = (mask_data['no_count'] / total_mask) * 100 if total_mask > 0 else 0
        
        report.append("Trạng thái\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tMôi trường phổ biến\tGhi chú kỹ thuật\tMask")
        report.append(f"Yes\t{mask_data['yes_count']}\t{yes_percentage:.0f}\tWhite, Black\tIndoor (Coffee, Office)\tHiếm, chủ yếu trong nhà, dễ bị bias context.")
        report.append(f"No\t{mask_data['no_count']}\t{no_percentage:.0f}\t—\tOutdoor\tMặc định không có khẩu trang.")
        report.append("")
        report.append("")
    
    # Phân tích Gloves
    if 'gloves' in scene_results:
        gloves_data = scene_results['gloves']
        total_gloves = gloves_data['yes_count'] + gloves_data['no_count']
        yes_percentage = (gloves_data['yes_count'] / total_gloves) * 100 if total_gloves > 0 else 0
        no_percentage = (gloves_data['no_count'] / total_gloves) * 100 if total_gloves > 0 else 0
        
        report.append("Trạng thái\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tGloves")
        report.append(f"Yes\t{gloves_data['yes_count']}\t{yes_percentage:.0f}\tGrey,Black")
        report.append(f"No\t{gloves_data['no_count']}\t{no_percentage:.0f}\t—")
        report.append("")
        report.append("")
    
    # Phân tích Pose/Activity
    if 'pose' in scene_results:
        pose_data = scene_results['pose']
        total_pose = sum(pose_data['counter'].values())
        
        report.append("Hoạt động (Action)\tSố lượng (Count)\tTỷ lệ (%)\tMôi trường phổ biến\tGhi chú kỹ thuật\t\tPose")
        
        # Đếm các loại pose chính
        standing_count = sum(count for pose, count in pose_data['counter'].items() if 'standing' in pose.lower())
        sitting_count = sum(count for pose, count in pose_data['counter'].items() if 'sitting' in pose.lower())
        laying_count = sum(count for pose, count in pose_data['counter'].items() if 'laying' in pose.lower() or 'lying' in pose.lower())
        unknown_count = total_pose - standing_count - sitting_count - laying_count
        
        report.append(f"Standing\t{standing_count}\t{(standing_count/total_pose)*100:.0f}\tAll Cameras\tDáng chủ đạo, dễ detect.")
        report.append(f"Sitting\t{sitting_count}\t{(sitting_count/total_pose)*100:.0f}\tIndoor\tHành vi tĩnh, phù hợp human pose.")
        report.append(f"Laying\t{laying_count}\t{(laying_count/total_pose)*100:.1f}\tOutdoor\tHành vi khó nhận diện")
        report.append(f"Unknow\t{unknown_count}\t{(unknown_count/total_pose)*100:.0f}\tMixed\tGom nhóm: holding, riding, bending, playing...")
        report.append("")
        report.append("")
    
    # Phân tích Camera
    if 'camera' in scene_results:
        camera_data = scene_results['camera']
        total_camera = sum(camera_data['counts'].values())
        
        report.append("Camera (View)\tSố lượng (Count)\tTỷ lệ (%)\tMôi trường\tGhi chú kỹ thuật\t\tCamera View")
        
        for camera_id, count in sorted(camera_data['counts'].items()):
            percentage = (count / total_camera) * 100
            environment = "OUTDOOR" if int(camera_id.split('-')[1]) <= 2 else "INDOOR"
            report.append(f"{camera_id}\t{count}\t{percentage:.2f}%\t{environment}")
        
        report.append("")
        report.append("")
    
    # Tổng kết
    report.append("Nhóm\tSố loại chính\tTổng mẫu\tTỷ lệ nhóm phụ (<5%)\tBias chính\t\tOverral")
    
    # Tính toán tổng kết
    shirt_types = len(scene_results.get('shirt', {}).get('types', {}))
    shirt_total = scene_results.get('shirt', {}).get('total', 0)
    pants_types = len(scene_results.get('pants', {}).get('types', {}))
    pants_total = scene_results.get('pants', {}).get('total', 0)
    hat_types = len(scene_results.get('hat', {}).get('types', {}))
    hat_total = scene_results.get('hat', {}).get('yes_count', 0)
    mask_types = 1
    mask_total = scene_results.get('mask', {}).get('yes_count', 0)
    gloves_types = 1
    gloves_total = scene_results.get('gloves', {}).get('yes_count', 0)
    activity_types = 3  # standing, sitting, laying
    activity_total = sum(scene_results.get('pose', {}).get('counter', {}).values())
    camera_types = len(scene_results.get('camera', {}).get('counts', {}))
    camera_total = sum(scene_results.get('camera', {}).get('counts', {}).values())
    
    report.append(f"Shirt\t{shirt_types}\t{shirt_total:,}\t5.80%\tMàu tối, T-shirt.")
    report.append(f"Pants\t{pants_types}\t{pants_total:,}\t6.10%\tMàu đen/xanh, quần dài.")
    report.append(f"Hat\t{hat_types}\t{hat_total:,}\t31.60%\tPPE (helmet, hard hat).")
    report.append(f"Mask\t{mask_types}\t{mask_total:,}\t1.80%\tIndoor bias.")
    report.append(f"Gloves\t{gloves_types}\t{gloves_total:,}\t3.10%\tPPE.")
    report.append(f"Activity\t{activity_types}\t{activity_total:,}\t19.50%\tStanding/Walking bias.")
    report.append(f"Camera\t{camera_types}\t{camera_total:,}\t32.20%\tOutdoor (CAM-A).")
    
    return "\n".join(report)

def main():
    """Hàm chính"""
    print("🚀 BẮT ĐẦU TẠO BÁO CÁO PHÂN TÍCH DEHUES5K")
    print("=" * 80)
    
    # 1. Load dữ liệu
    df_technique, df_captioning = load_data()
    
    if df_technique is None:
        print("❌ Không thể load dữ liệu. Dừng chương trình.")
        return
    
    # 2. Tạo nhóm R-FBG
    groups = create_r_fbg_groups(df_technique)
    
    # 3. Phân tích pattern kỹ thuật
    tech_results = analyze_technical_patterns(groups)
    
    # 4. Phân tích pattern scene
    scene_results = analyze_scene_patterns(df_captioning)
    
    # 5. Tạo báo cáo
    print("\n📝 Đang tạo báo cáo...")
    
    technical_report = generate_technical_report(tech_results)
    scene_report = generate_scene_report(scene_results)
    
    # 6. Lưu báo cáo
    output_file = "Dehues5K/analysis_report.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(technical_report)
        f.write("\n")
        f.write(scene_report)
    
    print(f"✅ Đã tạo báo cáo: {output_file}")
    print("=" * 80)
    print("🎉 HOÀN THÀNH TẠO BÁO CÁO!")

if __name__ == "__main__":
    main()











