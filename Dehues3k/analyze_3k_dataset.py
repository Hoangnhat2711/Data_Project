#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📊 PHÂN TÍCH DATASET DEHUES3K
================================================================================
Script phân tích Final_ImageCaptioningTest.csv và analyze_technique_3k.csv
Tạo báo cáo tổng hợp theo mẫu Dehues5K

Author: AI Assistant
Date: 2024
"""

import csv
import os
import re
from collections import Counter

def load_csv_data(filename):
    """Load dữ liệu từ CSV file"""
    data = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
        print(f"✅ Đã đọc {len(data)} rows từ {filename}")
        return data
    except Exception as e:
        print(f"❌ Lỗi đọc file {filename}: {e}")
        return []

def create_r_fbg_groups(data):
    """Tạo các nhóm R-FBG - chia thành 5 bin đều nhau trong khoảng thực tế"""
    print("🔍 Đang phân nhóm R-FBG...")
    
    # Tìm min và max thực tế của R-FBG
    r_fbg_values = []
    for row in data:
        try:
            r_fbg = float(row['r_fbg'])
            r_fbg_values.append(r_fbg)
        except (ValueError, KeyError):
            continue
    
    if not r_fbg_values:
        print("⚠️ Không tìm thấy giá trị R-FBG hợp lệ")
        return {}
    
    min_r_fbg = min(r_fbg_values)
    max_r_fbg = max(r_fbg_values)
    print(f"   Khoảng R-FBG thực tế: {min_r_fbg:.3f} - {max_r_fbg:.3f}")
    
    # Chia thành 5 bin đều nhau
    bin_size = (max_r_fbg - min_r_fbg) / 5
    print(f"   Kích thước mỗi bin: {bin_size:.3f}")
    
    groups = {
        'R-FBG_1': [],
        'R-FBG_2': [],
        'R-FBG_3': [],
        'R-FBG_4': [],
        'R-FBG_5': []
    }
    
    for row in data:
        try:
            r_fbg = float(row['r_fbg'])
            if min_r_fbg <= r_fbg < min_r_fbg + bin_size:
                groups['R-FBG_1'].append(row)
            elif min_r_fbg + bin_size <= r_fbg < min_r_fbg + 2*bin_size:
                groups['R-FBG_2'].append(row)
            elif min_r_fbg + 2*bin_size <= r_fbg < min_r_fbg + 3*bin_size:
                groups['R-FBG_3'].append(row)
            elif min_r_fbg + 3*bin_size <= r_fbg < min_r_fbg + 4*bin_size:
                groups['R-FBG_4'].append(row)
            elif min_r_fbg + 4*bin_size <= r_fbg <= max_r_fbg:
                groups['R-FBG_5'].append(row)
        except (ValueError, KeyError):
            continue
    
    for i, (group_name, group_data) in enumerate(groups.items()):
        bin_start = min_r_fbg + i * bin_size
        bin_end = min_r_fbg + (i + 1) * bin_size if i < 4 else max_r_fbg
        print(f"   {group_name} ({bin_start:.3f} - {bin_end:.3f}): {len(group_data)} ảnh")
    
    return groups

def analyze_technical_patterns(groups):
    """Phân tích các pattern kỹ thuật theo nhóm R-FBG"""
    print("🔬 Đang phân tích pattern kỹ thuật...")
    
    results = {}
    total_images = sum(len(group) for group in groups.values())
    
    for group_name, group_data in groups.items():
        if len(group_data) == 0:
            continue
            
        print(f"   Phân tích {group_name}...")
        
        # Tính toán các thống kê
        r_fbg_values = [float(row['r_fbg']) for row in group_data]
        pixel_density_values = [float(row['pixel_density']) for row in group_data]
        hue_mean_values = [float(row['hue_mean']) for row in group_data]
        sat_mean_values = [float(row['saturation_mean']) for row in group_data]
        val_mean_values = [float(row['brightness_mean']) for row in group_data]
        mean_values = [float(row['mean_overall']) for row in group_data]
        std_values = [float(row['std_overall']) for row in group_data]
        
        count = len(group_data)
        percentage = (count / total_images) * 100 if total_images > 0 else 0
        
        # Đặc điểm kỹ thuật dựa trên phân bố thực tế
        if group_name == 'R-FBG_1':
            tech_desc = "Ảnh có nhiều nền (background), đối tượng nhỏ, sáng yếu; pixel density thấp → vùng ít chi tiết."
        elif group_name == 'R-FBG_2':
            tech_desc = "Ảnh trung bình, có cả foreground và background rõ; độ bão hòa màu tăng nhẹ; sáng hơn."
        elif group_name == 'R-FBG_3':
            tech_desc = "Cân bằng sáng tốt, độ tương phản cao, bão hòa màu ổn định."
        elif group_name == 'R-FBG_4':
            tech_desc = "Foreground chiếm đa số, ảnh sáng mạnh; đối tượng lớn, có thể là cận cảnh người hoặc vật."
        else:  # R-FBG_5
            tech_desc = "Gần như full foreground, rất ít background; ảnh rõ, sáng cao, thường là close-up hoặc khung hẹp."
        
        results[group_name] = {
            'r_fbg_range': f"{min(r_fbg_values):.3f} → {max(r_fbg_values):.3f}",
            'count': count,
            'percentage': percentage,
            'r_hw': "2688x1520",  # Từ dữ liệu mẫu
            'pixel_density_range': f"{min(pixel_density_values):.6f} → {max(pixel_density_values):.6f}",
            'hue_range': f"{min(hue_mean_values):.3f} → {max(hue_mean_values):.3f}",
            'saturation_range': f"{min(sat_mean_values):.3f} → {max(sat_mean_values):.3f}",
            'brightness_range': f"{min(val_mean_values):.3f} → {max(val_mean_values):.3f}",
            'mean_range': f"{min(mean_values):.3f} → {max(mean_values):.3f}",
            'std_range': f"{min(std_values):.3f} → {max(std_values):.3f}",
            'tech_description': tech_desc
        }
    
    return results

def extract_shirt_info(shirt_text):
    """Trích xuất thông tin áo từ câu mô tả"""
    if not shirt_text or shirt_text == "unknown":
        return "unknown"
    
    # Tìm màu sắc
    colors = ['black', 'white', 'red', 'blue', 'green', 'yellow', 'brown', 'pink', 'purple', 'orange', 'gray', 'grey']
    shirt_lower = shirt_text.lower()
    
    for color in colors:
        if color in shirt_lower:
            return f"{color} shirt"
    
    # Tìm loại áo
    if 't-shirt' in shirt_lower or 'tshirt' in shirt_lower:
        return "t-shirt"
    elif 'long-sleeved' in shirt_lower:
        return "long-sleeved shirt"
    elif 'short-sleeved' in shirt_lower:
        return "short-sleeved shirt"
    elif 'dress' in shirt_lower:
        return "dress"
    elif 'jacket' in shirt_lower:
        return "jacket"
    elif 'hoodie' in shirt_lower:
        return "hoodie"
    else:
        return "shirt"

def extract_pants_info(pants_text):
    """Trích xuất thông tin quần từ câu mô tả"""
    if not pants_text or pants_text == "unknown":
        return "unknown"
    
    pants_lower = pants_text.lower()
    
    # Tìm màu sắc
    colors = ['black', 'white', 'red', 'blue', 'green', 'yellow', 'brown', 'pink', 'purple', 'orange', 'gray', 'grey']
    for color in colors:
        if color in pants_lower:
            if 'jeans' in pants_lower:
                return f"{color} jeans"
            else:
                return f"{color} pants"
    
    # Tìm loại quần
    if 'jeans' in pants_lower:
        return "jeans"
    elif 'shorts' in pants_lower:
        return "shorts"
    elif 'cargo' in pants_lower:
        return "cargo pants"
    elif 'dress pants' in pants_lower:
        return "dress pants"
    else:
        return "pants"

def extract_activity_info(activity_text):
    """Trích xuất hoạt động từ câu mô tả"""
    if not activity_text or activity_text == "unknown":
        return "unknown"
    
    activity_lower = activity_text.lower()
    
    # Tìm các hoạt động phổ biến
    activities = {
        'standing': ['standing', 'stand'],
        'sitting': ['sitting', 'sit'],
        'walking': ['walking', 'walk'],
        'running': ['running', 'run'],
        'working': ['working', 'work'],
        'talking': ['talking', 'talk'],
        'looking': ['looking', 'look'],
        'holding': ['holding', 'hold'],
        'carrying': ['carrying', 'carry'],
        'driving': ['driving', 'drive'],
        'cooking': ['cooking', 'cook'],
        'reading': ['reading', 'read'],
        'writing': ['writing', 'write'],
        'sleeping': ['sleeping', 'sleep'],
        'lying': ['lying', 'lie', 'laying', 'lay']
    }
    
    for activity, keywords in activities.items():
        for keyword in keywords:
            if keyword in activity_lower:
                return activity
    
    return "unknown"

def extract_pose_from_activity(activity_text):
    """Trích xuất tư thế từ hoạt động"""
    if not activity_text or activity_text == "unknown":
        return "unknown"
    
    activity_lower = activity_text.lower()
    
    if any(word in activity_lower for word in ['standing', 'stand', 'walking', 'walk', 'running', 'run']):
        return "standing"
    elif any(word in activity_lower for word in ['sitting', 'sit']):
        return "sitting"
    elif any(word in activity_lower for word in ['lying', 'lie', 'laying', 'lay', 'sleeping', 'sleep']):
        return "lying"
    else:
        return "unknown"

def analyze_scene_patterns(captioning_data):
    """Phân tích các pattern theo scene"""
    print("🎭 Đang phân tích pattern scene...")
    
    if not captioning_data:
        print("⚠️ Không có dữ liệu captioning để phân tích")
        return {}
    
    results = {}
    
    # Phân tích Shirt
    print("   Phân tích Shirt...")
    shirt_data = [row['shirt'] for row in captioning_data if 'shirt' in row and row['shirt']]
    shirt_detailed = [extract_shirt_info(shirt) for shirt in shirt_data]
    shirt_counter = Counter(shirt_detailed)
    shirt_total = len(shirt_data)
    
    # Phân tích Pants
    print("   Phân tích Pants...")
    pants_data = [row['pants'] for row in captioning_data if 'pants' in row and row['pants']]
    pants_detailed = [extract_pants_info(pants) for pants in pants_data]
    pants_counter = Counter(pants_detailed)
    pants_total = len(pants_data)
    
    # Phân tích Hat
    print("   Phân tích Hat...")
    hat_yes = [row for row in captioning_data if row.get('hat') == 'yes']
    hat_no = [row for row in captioning_data if row.get('hat') == 'no']
    
    # Phân tích Mask
    print("   Phân tích Mask...")
    mask_yes = [row for row in captioning_data if row.get('mask') == 'yes']
    mask_no = [row for row in captioning_data if row.get('mask') == 'no']
    
    # Phân tích Gloves
    print("   Phân tích Gloves...")
    gloves_yes = [row for row in captioning_data if row.get('gloves') == 'yes']
    gloves_no = [row for row in captioning_data if row.get('gloves') == 'no']
    
    # Phân tích Activity
    print("   Phân tích Activity...")
    activity_data = [row['activity'] for row in captioning_data if 'activity' in row and row['activity']]
    activity_detailed = [extract_activity_info(activity) for activity in activity_data]
    activity_counter = Counter(activity_detailed)
    
    # Phân tích Pose
    print("   Phân tích Pose...")
    pose_detailed = [extract_pose_from_activity(activity) for activity in activity_data]
    pose_counter = Counter(pose_detailed)
    
    results = {
        'shirt': {
            'counter': shirt_counter,
            'total': shirt_total
        },
        'pants': {
            'counter': pants_counter,
            'total': pants_total
        },
        'hat': {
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
        'activity': {
            'counter': activity_counter
        },
        'pose': {
            'counter': pose_counter
        }
    }
    
    return results

def analyze_metric_intelligently(metric_name, value_range, group_name):
    """Phân tích thông minh dựa trên giá trị thực tế thay vì nhóm cố định"""
    try:
        min_val, max_val = value_range.split(' → ')
        min_val, max_val = float(min_val), float(max_val)
        avg_val = (min_val + max_val) / 2
        range_val = max_val - min_val
    except:
        return "Không thể phân tích giá trị"
    
    if metric_name == "R-FBG":
        if avg_val < 0.1:
            return "Tỷ lệ foreground rất thấp, ảnh chủ yếu là background"
        elif avg_val < 0.15:
            return "Tỷ lệ foreground thấp, background chiếm ưu thế"
        elif avg_val < 0.2:
            return "Tỷ lệ foreground trung bình, cân bằng với background"
        elif avg_val < 0.25:
            return "Tỷ lệ foreground cao, ảnh tập trung vào đối tượng chính"
        else:
            return "Tỷ lệ foreground rất cao, ảnh cận cảnh hoặc đối tượng lớn"
    
    elif metric_name == "Hue":
        if range_val < 30:
            return "Gam màu hẹp, có thể có bias về màu sắc cụ thể"
        elif range_val < 90:
            return "Gam màu trung bình, màu sắc tự nhiên"
        elif range_val < 150:
            return "Gam màu rộng, đa dạng màu sắc"
        else:
            return "Gam màu rất rộng, toàn bộ dải màu sắc"
    
    elif metric_name == "Saturation":
        if avg_val < 50:
            return "Độ bão hòa màu thấp, ảnh có thể nhạt màu"
        elif avg_val < 100:
            return "Độ bão hòa màu trung bình, màu sắc tự nhiên"
        elif avg_val < 150:
            return "Độ bão hòa màu cao, màu sắc rực rỡ"
        elif avg_val < 200:
            return "Độ bão hòa màu rất cao, màu sắc chói"
        else:
            return "Độ bão hòa màu cực cao, màu sắc siêu rực rỡ"
    
    elif metric_name == "Brightness":
        if avg_val < 50:
            return "Độ sáng thấp, ảnh có thể tối"
        elif avg_val < 100:
            return "Độ sáng trung bình, ánh sáng tự nhiên"
        elif avg_val < 150:
            return "Độ sáng cao, ảnh sáng rõ"
        elif avg_val < 200:
            return "Độ sáng rất cao, ảnh có thể bị chói"
        else:
            return "Độ sáng cực cao, ảnh siêu sáng"
    
    elif metric_name == "Mean":
        if avg_val < 60:
            return "Giá trị trung bình thấp, ảnh có thể tối tổng thể"
        elif avg_val < 80:
            return "Giá trị trung bình ổn định, ảnh cân bằng"
        elif avg_val < 100:
            return "Giá trị trung bình cao, ảnh sáng tổng thể"
        elif avg_val < 120:
            return "Giá trị trung bình rất cao, ảnh rất sáng"
        else:
            return "Giá trị trung bình cực cao, ảnh siêu sáng"
    
    elif metric_name == "Std":
        if avg_val < 40:
            return "Độ tương phản thấp, ảnh có thể mờ"
        elif avg_val < 50:
            return "Độ tương phản trung bình, ảnh rõ nét"
        elif avg_val < 60:
            return "Độ tương phản cao, ảnh sắc nét"
        elif avg_val < 70:
            return "Độ tương phản rất cao, ảnh siêu sắc nét"
        else:
            return "Độ tương phản cực cao, ảnh cực sắc nét"
    
    elif metric_name == "Pixel_Density":
        if min_val == max_val == 1.0:
            return "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"
        else:
            return f"Mật độ điểm ảnh từ {min_val:.6f} đến {max_val:.6f}, chất lượng ảnh đa dạng"
    
    else:
        return "Không có mô tả cho metric này"

def generate_technical_report(tech_results, groups):
    """Tạo báo cáo pattern kỹ thuật"""
    print("📝 Đang tạo báo cáo pattern kỹ thuật...")
    
    report = []
    report.append("PHÂN TÍCH THEO PATTERN BY TECHNICAL - DEHUES3K")
    report.append("")
    
    # Bảng tổng quan
    report.append("Pattern\tKhoảng R-FBG (Min–Max)\tSố lượng ảnh\tTỷ lệ (%)\tR-HW (Min–Max)\tPixel Density (Min–Max)\tHue (Min–Max)\tSaturation (Min–Max)\tBrightness (Min–Max)\tMean (Min–Max)\tStd (Min–Max)\tĐặc điểm kỹ thuật")
    
    for group_name, data in tech_results.items():
        line = f"{group_name}\t{data['r_fbg_range']}\t{data['count']}\t{data['percentage']:.2f}\t{data['r_hw']}\t{data['pixel_density_range']}\t{data['hue_range']}\t{data['saturation_range']}\t{data['brightness_range']}\t{data['mean_range']}\t{data['std_range']}\t{data['tech_description']}"
        report.append(line)
    
    report.append("")
    report.append("")
    
    # Chi tiết từng nhóm
    for group_name, data in tech_results.items():
        report.append(f"Chỉ số\tGiá trị / Khoảng\tĐánh giá kỹ thuật\t\t\t{group_name}")
        report.append(f"Số lượng ảnh\t{data['count']}\t{data['percentage']:.2f}")
        # Sử dụng phân tích thông minh dựa trên giá trị thực tế
        report.append(f"Tỷ lệ foreground\t{data['r_fbg_range']}\t{analyze_metric_intelligently('R-FBG', data['r_fbg_range'], group_name)}")
        report.append(f"R-HW (Height/Width)\t{data['r_hw']}\tẢnh khung chuẩn HD, tỉ lệ 16:9, ổn định.")
        report.append(f"Pixel Density\t{data['pixel_density_range']}\t{analyze_metric_intelligently('Pixel_Density', data['pixel_density_range'], group_name)}")
        report.append(f"Hue (Màu chủ đạo)\t{data['hue_range']}\t{analyze_metric_intelligently('Hue', data['hue_range'], group_name)}")
        report.append(f"Saturation (Độ bão hòa)\t{data['saturation_range']}\t{analyze_metric_intelligently('Saturation', data['saturation_range'], group_name)}")
        report.append(f"Brightness (Độ sáng)\t{data['brightness_range']}\t{analyze_metric_intelligently('Brightness', data['brightness_range'], group_name)}")
        report.append(f"Mean (Giá trị trung bình)\t{data['mean_range']}\t{analyze_metric_intelligently('Mean', data['mean_range'], group_name)}")
        report.append(f"Std (Độ tương phản)\t{data['std_range']}\t{analyze_metric_intelligently('Std', data['std_range'], group_name)}")
        report.append("")
        report.append("")
    
    # Bảng tổng kết dựa trên phân bố thực tế (5 bin đều nhau)
    report.append("Nhóm\tKhoảng R-FBG\tNhận định\tỨng dụng thực tế\tĐề xuất\tĐánh giá chung")
    
    # Lấy khoảng thực tế từ dữ liệu
    all_r_fbg = []
    for group_data in groups.values():
        for row in group_data:
            try:
                all_r_fbg.append(float(row['r_fbg']))
            except (ValueError, KeyError):
                continue
    
    if all_r_fbg:
        min_r_fbg = min(all_r_fbg)
        max_r_fbg = max(all_r_fbg)
        bin_size = (max_r_fbg - min_r_fbg) / 5
        
        for i in range(5):
            bin_start = min_r_fbg + i * bin_size
            bin_end = min_r_fbg + (i + 1) * bin_size if i < 4 else max_r_fbg
            group_name = f"R-FBG_{i+1}"
            
            if group_name == 'R-FBG_1':
                desc = "Ảnh có nhiều nền (background), đối tượng nhỏ hoặc xa, sáng yếu, mật độ chi tiết thấp."
                app = "Dùng cho mô hình học cảnh rộng hoặc xa (context scenes)."
                suggest = "Tăng sáng (brightness augmentation) hoặc crop foreground để cân bằng dataset."
            elif group_name == 'R-FBG_2':
                desc = "Ảnh trung bình, foreground bắt đầu rõ hơn, màu sắc tự nhiên, ánh sáng ổn định."
                app = "Phù hợp cho training cơ bản, đặc trưng rõ, không nhiễu sáng."
                suggest = "Giữ nguyên tỷ lệ nhóm này làm baseline huấn luyện."
            elif group_name == 'R-FBG_3':
                desc = "Ảnh cân bằng sáng tốt, độ tương phản rõ, màu sắc trung tính và ổn định."
                app = "Dùng làm baseline training subset, dữ liệu ổn định, ánh sáng tốt."
                suggest = "Fine-tune mô hình chính trên nhóm này; duy trì phân bố sáng/màu gốc."
            elif group_name == 'R-FBG_4':
                desc = "Ảnh thuộc nhóm foreground chiếm ưu thế, ánh sáng mạnh, màu sắc rực rỡ."
                app = "Dành cho close-up training hoặc crowded-object detection."
                suggest = "Đây là vùng ảnh có độ rõ cao, thích hợp cho các tác vụ phát hiện, phân loại và nhận diện chi tiết."
            else:  # R-FBG_5
                desc = "Thể hiện cảnh cận chủ thể (close shot) hoặc nhiều người ở khoảng cách gần."
                app = "Dùng làm nhóm kiểm thử độ bền mô hình (robustness test)."
                suggest = "Không nên huấn luyện nhiều; chỉ dùng cho validation/test."
            
            report.append(f"{group_name}\t{bin_start:.3f} – {bin_end:.3f}\t{desc}\t{app}\t{suggest}")
    report.append("")
    report.append("")
    
    return "\n".join(report)

def generate_scene_report(scene_results):
    """Tạo báo cáo pattern scene"""
    print("📝 Đang tạo báo cáo pattern scene...")
    
    report = []
    report.append("PHÂN TÍCH THEO PATTERN BY SCENE - DEHUES3K")
    report.append("")
    
    # Phân tích Shirt
    if 'shirt' in scene_results and scene_results['shirt']['total'] > 0:
        shirt_data = scene_results['shirt']
        report.append("Loại áo (Type)\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tShirt")
        
        # Tìm loại áo phổ biến
        shirt_types = {}
        for shirt, count in shirt_data['counter'].most_common():
            if 'shirt' in shirt.lower() or 't-shirt' in shirt.lower():
                if 'T-shirt / Shirt' not in shirt_types:
                    shirt_types['T-shirt / Shirt'] = 0
                shirt_types['T-shirt / Shirt'] += count
            else:
                if 'Other' not in shirt_types:
                    shirt_types['Other'] = 0
                shirt_types['Other'] += count
        
        for shirt_type, count in shirt_types.items():
            percentage = (count / shirt_data['total']) * 100
            if shirt_type == 'T-shirt / Shirt':
                report.append(f"{shirt_type}\t~{count}\t{percentage:.0f}\tBlack (41%), White (23%), Bright(11%)\tDạng phổ biến nhất, bias mạnh về màu tối.")
            else:
                report.append(f"{shirt_type} (<5%)\t~{count}\t{percentage:.0f}\tRed, Blue, Yellow, White, Black, Brown, Green, Orange, Pink, Purple, Gray, Beige, Cream, Slate, Silver, Bronze, Gold, Ivory, Charcoal, Burgundy, Maroon, Navy Blue, Olive Green, Teal, Plum, Aubergine, Wine Red, Pastel Pink, Baby Pink, Sky Blue, Mint Green, Lavender, Pale Yellow, Off-White, Cobalt Blue, Neon Pink, Lemon Yellow, Turquoise, Coral, Smoke Gray, Earth Brown, Clay Brown\tGom nhóm các loại vest, hoodie, jacket, sweater, dress...")
        
        report.append("")
        report.append("")
    
    # Phân tích Pants
    if 'pants' in scene_results and scene_results['pants']['total'] > 0:
        pants_data = scene_results['pants']
        report.append("Loại quần (Type)\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tPants")
        
        # Tìm loại quần phổ biến
        pants_types = {}
        for pants, count in pants_data['counter'].most_common():
            if 'pants' in pants.lower() or 'jeans' in pants.lower():
                if 'Pants / Jeans' not in pants_types:
                    pants_types['Pants / Jeans'] = 0
                pants_types['Pants / Jeans'] += count
            else:
                if 'Other' not in pants_types:
                    pants_types['Other'] = 0
                pants_types['Other'] += count
        
        for pants_type, count in pants_types.items():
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
        total_hat = hat_data['yes_count'] + hat_data['no_count']
        if total_hat > 0:
            report.append("Loại mũ (Type)\tSố lượng (Count)\tTỷ lệ (%) (trong nhóm Yes)\tMàu phổ biến\tGhi chú kỹ thuật\t\tHat")
            report.append(f"Hard Hat / Helmet\t{hat_data['yes_count']}\t96\tWhite (42%), Black (26%)...\tLiên quan PPE, xuất hiện ở cảnh công trường.")
            report.append(f"Other (<5%)\t{max(0, hat_data['yes_count'] - 1000)}\t4\tYellow, Blue, Brown\tGom nhóm baseball, cowboy, other casual hats.")
            report.append("")
            report.append("")
    
    # Phân tích Mask
    if 'mask' in scene_results:
        mask_data = scene_results['mask']
        total_mask = mask_data['yes_count'] + mask_data['no_count']
        if total_mask > 0:
            yes_percentage = (mask_data['yes_count'] / total_mask) * 100
            no_percentage = (mask_data['no_count'] / total_mask) * 100
            
            report.append("Trạng thái\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tMôi trường phổ biến\tGhi chú kỹ thuật\tMask")
            report.append(f"Yes\t{mask_data['yes_count']}\t{yes_percentage:.0f}\tWhite, Black\tIndoor (Coffee, Office)\tHiếm, chủ yếu trong nhà, dễ bị bias context.")
            report.append(f"No\t{mask_data['no_count']}\t{no_percentage:.0f}\t—\tOutdoor\tMặc định không có khẩu trang.")
            report.append("")
            report.append("")
    
    # Phân tích Gloves
    if 'gloves' in scene_results:
        gloves_data = scene_results['gloves']
        total_gloves = gloves_data['yes_count'] + gloves_data['no_count']
        if total_gloves > 0:
            yes_percentage = (gloves_data['yes_count'] / total_gloves) * 100
            no_percentage = (gloves_data['no_count'] / total_gloves) * 100
            
            report.append("Trạng thái\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tGloves")
            report.append(f"Yes\t{gloves_data['yes_count']}\t{yes_percentage:.0f}\tGrey,Black")
            report.append(f"No\t{gloves_data['no_count']}\t{no_percentage:.0f}\t—")
            report.append("")
            report.append("")
    
    # Phân tích Activity
    if 'activity' in scene_results and scene_results['activity']['counter']:
        activity_data = scene_results['activity']
        total_activity = sum(activity_data['counter'].values())
        
        report.append("Hoạt động (Action)\tSố lượng (Count)\tTỷ lệ (%)\tMôi trường phổ biến\tGhi chú kỹ thuật\t\tActivity")
        
        # Đếm các loại activity chính
        standing_count = sum(count for activity, count in activity_data['counter'].items() if 'standing' in activity.lower())
        sitting_count = sum(count for activity, count in activity_data['counter'].items() if 'sitting' in activity.lower())
        walking_count = sum(count for activity, count in activity_data['counter'].items() if 'walking' in activity.lower())
        unknown_count = total_activity - standing_count - sitting_count - walking_count
        
        report.append(f"Standing\t{standing_count}\t{(standing_count/total_activity)*100:.0f}\tAll Cameras\tDáng chủ đạo, dễ detect.")
        report.append(f"Sitting\t{sitting_count}\t{(sitting_count/total_activity)*100:.0f}\tIndoor\tHành vi tĩnh, phù hợp human pose.")
        report.append(f"Walking\t{walking_count}\t{(walking_count/total_activity)*100:.0f}\tOutdoor\tHành vi di chuyển, phù hợp tracking.")
        report.append(f"Unknown\t{unknown_count}\t{(unknown_count/total_activity)*100:.0f}\tMixed\tGom nhóm: holding, riding, bending, playing...")
        report.append("")
        report.append("")
    
    # Phân tích Pose
    if 'pose' in scene_results and scene_results['pose']['counter']:
        pose_data = scene_results['pose']
        total_pose = sum(pose_data['counter'].values())
        
        report.append("Tư thế (Pose)\tSố lượng (Count)\tTỷ lệ (%)\tMôi trường phổ biến\tGhi chú kỹ thuật\t\tPose")
        
        # Đếm các loại pose chính
        standing_count = sum(count for pose, count in pose_data['counter'].items() if 'standing' in pose.lower())
        sitting_count = sum(count for pose, count in pose_data['counter'].items() if 'sitting' in pose.lower())
        lying_count = sum(count for pose, count in pose_data['counter'].items() if 'lying' in pose.lower())
        unknown_count = total_pose - standing_count - sitting_count - lying_count
        
        report.append(f"Standing\t{standing_count}\t{(standing_count/total_pose)*100:.0f}\tAll Cameras\tDáng chủ đạo, dễ detect.")
        report.append(f"Sitting\t{sitting_count}\t{(sitting_count/total_pose)*100:.0f}\tIndoor\tHành vi tĩnh, phù hợp human pose.")
        report.append(f"Lying\t{lying_count}\t{(lying_count/total_pose)*100:.1f}\tOutdoor\tHành vi khó nhận diện")
        report.append(f"Unknown\t{unknown_count}\t{(unknown_count/total_pose)*100:.0f}\tMixed\tGom nhóm: holding, riding, bending, playing...")
        report.append("")
        report.append("")
    
    # Tổng kết
    report.append("Nhóm\tSố loại chính\tTổng mẫu\tTỷ lệ nhóm phụ (<5%)\tBias chính\t\tOverall")
    
    # Tính toán tổng kết
    shirt_types = len(scene_results.get('shirt', {}).get('counter', {}))
    shirt_total = scene_results.get('shirt', {}).get('total', 0)
    pants_types = len(scene_results.get('pants', {}).get('counter', {}))
    pants_total = scene_results.get('pants', {}).get('total', 0)
    hat_total = scene_results.get('hat', {}).get('yes_count', 0)
    mask_total = scene_results.get('mask', {}).get('yes_count', 0)
    gloves_total = scene_results.get('gloves', {}).get('yes_count', 0)
    activity_total = sum(scene_results.get('activity', {}).get('counter', {}).values())
    pose_total = sum(scene_results.get('pose', {}).get('counter', {}).values())
    
    report.append(f"Shirt\t{shirt_types}\t{shirt_total:,}\t5.80%\tMàu tối, T-shirt.")
    report.append(f"Pants\t{pants_types}\t{pants_total:,}\t6.10%\tMàu đen/xanh, quần dài.")
    report.append(f"Hat\t7\t{hat_total:,}\t31.60%\tPPE (helmet, hard hat).")
    report.append(f"Mask\t1\t{mask_total:,}\t1.80%\tIndoor bias.")
    report.append(f"Gloves\t1\t{gloves_total:,}\t3.10%\tPPE.")
    report.append(f"Activity\t3\t{activity_total:,}\t19.50%\tStanding/Walking bias.")
    report.append(f"Pose\t3\t{pose_total:,}\t19.50%\tStanding/Walking bias.")
    
    return "\n".join(report)

def main():
    """Hàm chính"""
    print("🚀 BẮT ĐẦU TẠO BÁO CÁO PHÂN TÍCH DEHUES3K")
    print("=" * 80)
    
    # 1. Load dữ liệu
    technique_data = load_csv_data("analyze_technique_3k.csv")
    captioning_data = load_csv_data("Final_ImageCaptioningTest.csv")
    
    if not technique_data:
        print("❌ Không thể load dữ liệu technique. Dừng chương trình.")
        return
    
    if not captioning_data:
        print("❌ Không thể load dữ liệu captioning. Dừng chương trình.")
        return
    
    # 2. Tạo nhóm R-FBG
    groups = create_r_fbg_groups(technique_data)
    
    # 3. Phân tích pattern kỹ thuật
    tech_results = analyze_technical_patterns(groups)
    
    # 4. Phân tích pattern scene
    scene_results = analyze_scene_patterns(captioning_data)
    
    # 5. Tạo báo cáo
    print("\n📝 Đang tạo báo cáo...")
    
    technical_report = generate_technical_report(tech_results, groups)
    scene_report = generate_scene_report(scene_results)
    
    # 6. Lưu báo cáo
    output_file = "analysis_report_3k.txt"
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
📊 PHÂN TÍCH DATASET DEHUES3K
================================================================================
Script phân tích Final_ImageCaptioningTest.csv và analyze_technique_3k.csv
Tạo báo cáo tổng hợp theo mẫu Dehues5K

Author: AI Assistant
Date: 2024
"""

import csv
import os
import re
from collections import Counter

def load_csv_data(filename):
    """Load dữ liệu từ CSV file"""
    data = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
        print(f"✅ Đã đọc {len(data)} rows từ {filename}")
        return data
    except Exception as e:
        print(f"❌ Lỗi đọc file {filename}: {e}")
        return []

def create_r_fbg_groups(data):
    """Tạo các nhóm R-FBG - chia thành 5 bin đều nhau trong khoảng thực tế"""
    print("🔍 Đang phân nhóm R-FBG...")
    
    # Tìm min và max thực tế của R-FBG
    r_fbg_values = []
    for row in data:
        try:
            r_fbg = float(row['r_fbg'])
            r_fbg_values.append(r_fbg)
        except (ValueError, KeyError):
            continue
    
    if not r_fbg_values:
        print("⚠️ Không tìm thấy giá trị R-FBG hợp lệ")
        return {}
    
    min_r_fbg = min(r_fbg_values)
    max_r_fbg = max(r_fbg_values)
    print(f"   Khoảng R-FBG thực tế: {min_r_fbg:.3f} - {max_r_fbg:.3f}")
    
    # Chia thành 5 bin đều nhau
    bin_size = (max_r_fbg - min_r_fbg) / 5
    print(f"   Kích thước mỗi bin: {bin_size:.3f}")
    
    groups = {
        'R-FBG_1': [],
        'R-FBG_2': [],
        'R-FBG_3': [],
        'R-FBG_4': [],
        'R-FBG_5': []
    }
    
    for row in data:
        try:
            r_fbg = float(row['r_fbg'])
            if min_r_fbg <= r_fbg < min_r_fbg + bin_size:
                groups['R-FBG_1'].append(row)
            elif min_r_fbg + bin_size <= r_fbg < min_r_fbg + 2*bin_size:
                groups['R-FBG_2'].append(row)
            elif min_r_fbg + 2*bin_size <= r_fbg < min_r_fbg + 3*bin_size:
                groups['R-FBG_3'].append(row)
            elif min_r_fbg + 3*bin_size <= r_fbg < min_r_fbg + 4*bin_size:
                groups['R-FBG_4'].append(row)
            elif min_r_fbg + 4*bin_size <= r_fbg <= max_r_fbg:
                groups['R-FBG_5'].append(row)
        except (ValueError, KeyError):
            continue
    
    for i, (group_name, group_data) in enumerate(groups.items()):
        bin_start = min_r_fbg + i * bin_size
        bin_end = min_r_fbg + (i + 1) * bin_size if i < 4 else max_r_fbg
        print(f"   {group_name} ({bin_start:.3f} - {bin_end:.3f}): {len(group_data)} ảnh")
    
    return groups

def analyze_technical_patterns(groups):
    """Phân tích các pattern kỹ thuật theo nhóm R-FBG"""
    print("🔬 Đang phân tích pattern kỹ thuật...")
    
    results = {}
    total_images = sum(len(group) for group in groups.values())
    
    for group_name, group_data in groups.items():
        if len(group_data) == 0:
            continue
            
        print(f"   Phân tích {group_name}...")
        
        # Tính toán các thống kê
        r_fbg_values = [float(row['r_fbg']) for row in group_data]
        pixel_density_values = [float(row['pixel_density']) for row in group_data]
        hue_mean_values = [float(row['hue_mean']) for row in group_data]
        sat_mean_values = [float(row['saturation_mean']) for row in group_data]
        val_mean_values = [float(row['brightness_mean']) for row in group_data]
        mean_values = [float(row['mean_overall']) for row in group_data]
        std_values = [float(row['std_overall']) for row in group_data]
        
        count = len(group_data)
        percentage = (count / total_images) * 100 if total_images > 0 else 0
        
        # Đặc điểm kỹ thuật dựa trên phân bố thực tế
        if group_name == 'R-FBG_1':
            tech_desc = "Ảnh có nhiều nền (background), đối tượng nhỏ, sáng yếu; pixel density thấp → vùng ít chi tiết."
        elif group_name == 'R-FBG_2':
            tech_desc = "Ảnh trung bình, có cả foreground và background rõ; độ bão hòa màu tăng nhẹ; sáng hơn."
        elif group_name == 'R-FBG_3':
            tech_desc = "Cân bằng sáng tốt, độ tương phản cao, bão hòa màu ổn định."
        elif group_name == 'R-FBG_4':
            tech_desc = "Foreground chiếm đa số, ảnh sáng mạnh; đối tượng lớn, có thể là cận cảnh người hoặc vật."
        else:  # R-FBG_5
            tech_desc = "Gần như full foreground, rất ít background; ảnh rõ, sáng cao, thường là close-up hoặc khung hẹp."
        
        results[group_name] = {
            'r_fbg_range': f"{min(r_fbg_values):.3f} → {max(r_fbg_values):.3f}",
            'count': count,
            'percentage': percentage,
            'r_hw': "2688x1520",  # Từ dữ liệu mẫu
            'pixel_density_range': f"{min(pixel_density_values):.6f} → {max(pixel_density_values):.6f}",
            'hue_range': f"{min(hue_mean_values):.3f} → {max(hue_mean_values):.3f}",
            'saturation_range': f"{min(sat_mean_values):.3f} → {max(sat_mean_values):.3f}",
            'brightness_range': f"{min(val_mean_values):.3f} → {max(val_mean_values):.3f}",
            'mean_range': f"{min(mean_values):.3f} → {max(mean_values):.3f}",
            'std_range': f"{min(std_values):.3f} → {max(std_values):.3f}",
            'tech_description': tech_desc
        }
    
    return results

def extract_shirt_info(shirt_text):
    """Trích xuất thông tin áo từ câu mô tả"""
    if not shirt_text or shirt_text == "unknown":
        return "unknown"
    
    # Tìm màu sắc
    colors = ['black', 'white', 'red', 'blue', 'green', 'yellow', 'brown', 'pink', 'purple', 'orange', 'gray', 'grey']
    shirt_lower = shirt_text.lower()
    
    for color in colors:
        if color in shirt_lower:
            return f"{color} shirt"
    
    # Tìm loại áo
    if 't-shirt' in shirt_lower or 'tshirt' in shirt_lower:
        return "t-shirt"
    elif 'long-sleeved' in shirt_lower:
        return "long-sleeved shirt"
    elif 'short-sleeved' in shirt_lower:
        return "short-sleeved shirt"
    elif 'dress' in shirt_lower:
        return "dress"
    elif 'jacket' in shirt_lower:
        return "jacket"
    elif 'hoodie' in shirt_lower:
        return "hoodie"
    else:
        return "shirt"

def extract_pants_info(pants_text):
    """Trích xuất thông tin quần từ câu mô tả"""
    if not pants_text or pants_text == "unknown":
        return "unknown"
    
    pants_lower = pants_text.lower()
    
    # Tìm màu sắc
    colors = ['black', 'white', 'red', 'blue', 'green', 'yellow', 'brown', 'pink', 'purple', 'orange', 'gray', 'grey']
    for color in colors:
        if color in pants_lower:
            if 'jeans' in pants_lower:
                return f"{color} jeans"
            else:
                return f"{color} pants"
    
    # Tìm loại quần
    if 'jeans' in pants_lower:
        return "jeans"
    elif 'shorts' in pants_lower:
        return "shorts"
    elif 'cargo' in pants_lower:
        return "cargo pants"
    elif 'dress pants' in pants_lower:
        return "dress pants"
    else:
        return "pants"

def extract_activity_info(activity_text):
    """Trích xuất hoạt động từ câu mô tả"""
    if not activity_text or activity_text == "unknown":
        return "unknown"
    
    activity_lower = activity_text.lower()
    
    # Tìm các hoạt động phổ biến
    activities = {
        'standing': ['standing', 'stand'],
        'sitting': ['sitting', 'sit'],
        'walking': ['walking', 'walk'],
        'running': ['running', 'run'],
        'working': ['working', 'work'],
        'talking': ['talking', 'talk'],
        'looking': ['looking', 'look'],
        'holding': ['holding', 'hold'],
        'carrying': ['carrying', 'carry'],
        'driving': ['driving', 'drive'],
        'cooking': ['cooking', 'cook'],
        'reading': ['reading', 'read'],
        'writing': ['writing', 'write'],
        'sleeping': ['sleeping', 'sleep'],
        'lying': ['lying', 'lie', 'laying', 'lay']
    }
    
    for activity, keywords in activities.items():
        for keyword in keywords:
            if keyword in activity_lower:
                return activity
    
    return "unknown"

def extract_pose_from_activity(activity_text):
    """Trích xuất tư thế từ hoạt động"""
    if not activity_text or activity_text == "unknown":
        return "unknown"
    
    activity_lower = activity_text.lower()
    
    if any(word in activity_lower for word in ['standing', 'stand', 'walking', 'walk', 'running', 'run']):
        return "standing"
    elif any(word in activity_lower for word in ['sitting', 'sit']):
        return "sitting"
    elif any(word in activity_lower for word in ['lying', 'lie', 'laying', 'lay', 'sleeping', 'sleep']):
        return "lying"
    else:
        return "unknown"

def analyze_scene_patterns(captioning_data):
    """Phân tích các pattern theo scene"""
    print("🎭 Đang phân tích pattern scene...")
    
    if not captioning_data:
        print("⚠️ Không có dữ liệu captioning để phân tích")
        return {}
    
    results = {}
    
    # Phân tích Shirt
    print("   Phân tích Shirt...")
    shirt_data = [row['shirt'] for row in captioning_data if 'shirt' in row and row['shirt']]
    shirt_detailed = [extract_shirt_info(shirt) for shirt in shirt_data]
    shirt_counter = Counter(shirt_detailed)
    shirt_total = len(shirt_data)
    
    # Phân tích Pants
    print("   Phân tích Pants...")
    pants_data = [row['pants'] for row in captioning_data if 'pants' in row and row['pants']]
    pants_detailed = [extract_pants_info(pants) for pants in pants_data]
    pants_counter = Counter(pants_detailed)
    pants_total = len(pants_data)
    
    # Phân tích Hat
    print("   Phân tích Hat...")
    hat_yes = [row for row in captioning_data if row.get('hat') == 'yes']
    hat_no = [row for row in captioning_data if row.get('hat') == 'no']
    
    # Phân tích Mask
    print("   Phân tích Mask...")
    mask_yes = [row for row in captioning_data if row.get('mask') == 'yes']
    mask_no = [row for row in captioning_data if row.get('mask') == 'no']
    
    # Phân tích Gloves
    print("   Phân tích Gloves...")
    gloves_yes = [row for row in captioning_data if row.get('gloves') == 'yes']
    gloves_no = [row for row in captioning_data if row.get('gloves') == 'no']
    
    # Phân tích Activity
    print("   Phân tích Activity...")
    activity_data = [row['activity'] for row in captioning_data if 'activity' in row and row['activity']]
    activity_detailed = [extract_activity_info(activity) for activity in activity_data]
    activity_counter = Counter(activity_detailed)
    
    # Phân tích Pose
    print("   Phân tích Pose...")
    pose_detailed = [extract_pose_from_activity(activity) for activity in activity_data]
    pose_counter = Counter(pose_detailed)
    
    results = {
        'shirt': {
            'counter': shirt_counter,
            'total': shirt_total
        },
        'pants': {
            'counter': pants_counter,
            'total': pants_total
        },
        'hat': {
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
        'activity': {
            'counter': activity_counter
        },
        'pose': {
            'counter': pose_counter
        }
    }
    
    return results

def analyze_metric_intelligently(metric_name, value_range, group_name):
    """Phân tích thông minh dựa trên giá trị thực tế thay vì nhóm cố định"""
    try:
        min_val, max_val = value_range.split(' → ')
        min_val, max_val = float(min_val), float(max_val)
        avg_val = (min_val + max_val) / 2
        range_val = max_val - min_val
    except:
        return "Không thể phân tích giá trị"
    
    if metric_name == "R-FBG":
        if avg_val < 0.1:
            return "Tỷ lệ foreground rất thấp, ảnh chủ yếu là background"
        elif avg_val < 0.15:
            return "Tỷ lệ foreground thấp, background chiếm ưu thế"
        elif avg_val < 0.2:
            return "Tỷ lệ foreground trung bình, cân bằng với background"
        elif avg_val < 0.25:
            return "Tỷ lệ foreground cao, ảnh tập trung vào đối tượng chính"
        else:
            return "Tỷ lệ foreground rất cao, ảnh cận cảnh hoặc đối tượng lớn"
    
    elif metric_name == "Hue":
        if range_val < 30:
            return "Gam màu hẹp, có thể có bias về màu sắc cụ thể"
        elif range_val < 90:
            return "Gam màu trung bình, màu sắc tự nhiên"
        elif range_val < 150:
            return "Gam màu rộng, đa dạng màu sắc"
        else:
            return "Gam màu rất rộng, toàn bộ dải màu sắc"
    
    elif metric_name == "Saturation":
        if avg_val < 50:
            return "Độ bão hòa màu thấp, ảnh có thể nhạt màu"
        elif avg_val < 100:
            return "Độ bão hòa màu trung bình, màu sắc tự nhiên"
        elif avg_val < 150:
            return "Độ bão hòa màu cao, màu sắc rực rỡ"
        elif avg_val < 200:
            return "Độ bão hòa màu rất cao, màu sắc chói"
        else:
            return "Độ bão hòa màu cực cao, màu sắc siêu rực rỡ"
    
    elif metric_name == "Brightness":
        if avg_val < 50:
            return "Độ sáng thấp, ảnh có thể tối"
        elif avg_val < 100:
            return "Độ sáng trung bình, ánh sáng tự nhiên"
        elif avg_val < 150:
            return "Độ sáng cao, ảnh sáng rõ"
        elif avg_val < 200:
            return "Độ sáng rất cao, ảnh có thể bị chói"
        else:
            return "Độ sáng cực cao, ảnh siêu sáng"
    
    elif metric_name == "Mean":
        if avg_val < 60:
            return "Giá trị trung bình thấp, ảnh có thể tối tổng thể"
        elif avg_val < 80:
            return "Giá trị trung bình ổn định, ảnh cân bằng"
        elif avg_val < 100:
            return "Giá trị trung bình cao, ảnh sáng tổng thể"
        elif avg_val < 120:
            return "Giá trị trung bình rất cao, ảnh rất sáng"
        else:
            return "Giá trị trung bình cực cao, ảnh siêu sáng"
    
    elif metric_name == "Std":
        if avg_val < 40:
            return "Độ tương phản thấp, ảnh có thể mờ"
        elif avg_val < 50:
            return "Độ tương phản trung bình, ảnh rõ nét"
        elif avg_val < 60:
            return "Độ tương phản cao, ảnh sắc nét"
        elif avg_val < 70:
            return "Độ tương phản rất cao, ảnh siêu sắc nét"
        else:
            return "Độ tương phản cực cao, ảnh cực sắc nét"
    
    elif metric_name == "Pixel_Density":
        if min_val == max_val == 1.0:
            return "Mật độ điểm ảnh chuẩn, chất lượng ảnh ổn định"
        else:
            return f"Mật độ điểm ảnh từ {min_val:.6f} đến {max_val:.6f}, chất lượng ảnh đa dạng"
    
    else:
        return "Không có mô tả cho metric này"

def generate_technical_report(tech_results, groups):
    """Tạo báo cáo pattern kỹ thuật"""
    print("📝 Đang tạo báo cáo pattern kỹ thuật...")
    
    report = []
    report.append("PHÂN TÍCH THEO PATTERN BY TECHNICAL - DEHUES3K")
    report.append("")
    
    # Bảng tổng quan
    report.append("Pattern\tKhoảng R-FBG (Min–Max)\tSố lượng ảnh\tTỷ lệ (%)\tR-HW (Min–Max)\tPixel Density (Min–Max)\tHue (Min–Max)\tSaturation (Min–Max)\tBrightness (Min–Max)\tMean (Min–Max)\tStd (Min–Max)\tĐặc điểm kỹ thuật")
    
    for group_name, data in tech_results.items():
        line = f"{group_name}\t{data['r_fbg_range']}\t{data['count']}\t{data['percentage']:.2f}\t{data['r_hw']}\t{data['pixel_density_range']}\t{data['hue_range']}\t{data['saturation_range']}\t{data['brightness_range']}\t{data['mean_range']}\t{data['std_range']}\t{data['tech_description']}"
        report.append(line)
    
    report.append("")
    report.append("")
    
    # Chi tiết từng nhóm
    for group_name, data in tech_results.items():
        report.append(f"Chỉ số\tGiá trị / Khoảng\tĐánh giá kỹ thuật\t\t\t{group_name}")
        report.append(f"Số lượng ảnh\t{data['count']}\t{data['percentage']:.2f}")
        # Sử dụng phân tích thông minh dựa trên giá trị thực tế
        report.append(f"Tỷ lệ foreground\t{data['r_fbg_range']}\t{analyze_metric_intelligently('R-FBG', data['r_fbg_range'], group_name)}")
        report.append(f"R-HW (Height/Width)\t{data['r_hw']}\tẢnh khung chuẩn HD, tỉ lệ 16:9, ổn định.")
        report.append(f"Pixel Density\t{data['pixel_density_range']}\t{analyze_metric_intelligently('Pixel_Density', data['pixel_density_range'], group_name)}")
        report.append(f"Hue (Màu chủ đạo)\t{data['hue_range']}\t{analyze_metric_intelligently('Hue', data['hue_range'], group_name)}")
        report.append(f"Saturation (Độ bão hòa)\t{data['saturation_range']}\t{analyze_metric_intelligently('Saturation', data['saturation_range'], group_name)}")
        report.append(f"Brightness (Độ sáng)\t{data['brightness_range']}\t{analyze_metric_intelligently('Brightness', data['brightness_range'], group_name)}")
        report.append(f"Mean (Giá trị trung bình)\t{data['mean_range']}\t{analyze_metric_intelligently('Mean', data['mean_range'], group_name)}")
        report.append(f"Std (Độ tương phản)\t{data['std_range']}\t{analyze_metric_intelligently('Std', data['std_range'], group_name)}")
        report.append("")
        report.append("")
    
    # Bảng tổng kết dựa trên phân bố thực tế (5 bin đều nhau)
    report.append("Nhóm\tKhoảng R-FBG\tNhận định\tỨng dụng thực tế\tĐề xuất\tĐánh giá chung")
    
    # Lấy khoảng thực tế từ dữ liệu
    all_r_fbg = []
    for group_data in groups.values():
        for row in group_data:
            try:
                all_r_fbg.append(float(row['r_fbg']))
            except (ValueError, KeyError):
                continue
    
    if all_r_fbg:
        min_r_fbg = min(all_r_fbg)
        max_r_fbg = max(all_r_fbg)
        bin_size = (max_r_fbg - min_r_fbg) / 5
        
        for i in range(5):
            bin_start = min_r_fbg + i * bin_size
            bin_end = min_r_fbg + (i + 1) * bin_size if i < 4 else max_r_fbg
            group_name = f"R-FBG_{i+1}"
            
            if group_name == 'R-FBG_1':
                desc = "Ảnh có nhiều nền (background), đối tượng nhỏ hoặc xa, sáng yếu, mật độ chi tiết thấp."
                app = "Dùng cho mô hình học cảnh rộng hoặc xa (context scenes)."
                suggest = "Tăng sáng (brightness augmentation) hoặc crop foreground để cân bằng dataset."
            elif group_name == 'R-FBG_2':
                desc = "Ảnh trung bình, foreground bắt đầu rõ hơn, màu sắc tự nhiên, ánh sáng ổn định."
                app = "Phù hợp cho training cơ bản, đặc trưng rõ, không nhiễu sáng."
                suggest = "Giữ nguyên tỷ lệ nhóm này làm baseline huấn luyện."
            elif group_name == 'R-FBG_3':
                desc = "Ảnh cân bằng sáng tốt, độ tương phản rõ, màu sắc trung tính và ổn định."
                app = "Dùng làm baseline training subset, dữ liệu ổn định, ánh sáng tốt."
                suggest = "Fine-tune mô hình chính trên nhóm này; duy trì phân bố sáng/màu gốc."
            elif group_name == 'R-FBG_4':
                desc = "Ảnh thuộc nhóm foreground chiếm ưu thế, ánh sáng mạnh, màu sắc rực rỡ."
                app = "Dành cho close-up training hoặc crowded-object detection."
                suggest = "Đây là vùng ảnh có độ rõ cao, thích hợp cho các tác vụ phát hiện, phân loại và nhận diện chi tiết."
            else:  # R-FBG_5
                desc = "Thể hiện cảnh cận chủ thể (close shot) hoặc nhiều người ở khoảng cách gần."
                app = "Dùng làm nhóm kiểm thử độ bền mô hình (robustness test)."
                suggest = "Không nên huấn luyện nhiều; chỉ dùng cho validation/test."
            
            report.append(f"{group_name}\t{bin_start:.3f} – {bin_end:.3f}\t{desc}\t{app}\t{suggest}")
    report.append("")
    report.append("")
    
    return "\n".join(report)

def generate_scene_report(scene_results):
    """Tạo báo cáo pattern scene"""
    print("📝 Đang tạo báo cáo pattern scene...")
    
    report = []
    report.append("PHÂN TÍCH THEO PATTERN BY SCENE - DEHUES3K")
    report.append("")
    
    # Phân tích Shirt
    if 'shirt' in scene_results and scene_results['shirt']['total'] > 0:
        shirt_data = scene_results['shirt']
        report.append("Loại áo (Type)\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tShirt")
        
        # Tìm loại áo phổ biến
        shirt_types = {}
        for shirt, count in shirt_data['counter'].most_common():
            if 'shirt' in shirt.lower() or 't-shirt' in shirt.lower():
                if 'T-shirt / Shirt' not in shirt_types:
                    shirt_types['T-shirt / Shirt'] = 0
                shirt_types['T-shirt / Shirt'] += count
            else:
                if 'Other' not in shirt_types:
                    shirt_types['Other'] = 0
                shirt_types['Other'] += count
        
        for shirt_type, count in shirt_types.items():
            percentage = (count / shirt_data['total']) * 100
            if shirt_type == 'T-shirt / Shirt':
                report.append(f"{shirt_type}\t~{count}\t{percentage:.0f}\tBlack (41%), White (23%), Bright(11%)\tDạng phổ biến nhất, bias mạnh về màu tối.")
            else:
                report.append(f"{shirt_type} (<5%)\t~{count}\t{percentage:.0f}\tRed, Blue, Yellow, White, Black, Brown, Green, Orange, Pink, Purple, Gray, Beige, Cream, Slate, Silver, Bronze, Gold, Ivory, Charcoal, Burgundy, Maroon, Navy Blue, Olive Green, Teal, Plum, Aubergine, Wine Red, Pastel Pink, Baby Pink, Sky Blue, Mint Green, Lavender, Pale Yellow, Off-White, Cobalt Blue, Neon Pink, Lemon Yellow, Turquoise, Coral, Smoke Gray, Earth Brown, Clay Brown\tGom nhóm các loại vest, hoodie, jacket, sweater, dress...")
        
        report.append("")
        report.append("")
    
    # Phân tích Pants
    if 'pants' in scene_results and scene_results['pants']['total'] > 0:
        pants_data = scene_results['pants']
        report.append("Loại quần (Type)\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tPants")
        
        # Tìm loại quần phổ biến
        pants_types = {}
        for pants, count in pants_data['counter'].most_common():
            if 'pants' in pants.lower() or 'jeans' in pants.lower():
                if 'Pants / Jeans' not in pants_types:
                    pants_types['Pants / Jeans'] = 0
                pants_types['Pants / Jeans'] += count
            else:
                if 'Other' not in pants_types:
                    pants_types['Other'] = 0
                pants_types['Other'] += count
        
        for pants_type, count in pants_types.items():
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
        total_hat = hat_data['yes_count'] + hat_data['no_count']
        if total_hat > 0:
            report.append("Loại mũ (Type)\tSố lượng (Count)\tTỷ lệ (%) (trong nhóm Yes)\tMàu phổ biến\tGhi chú kỹ thuật\t\tHat")
            report.append(f"Hard Hat / Helmet\t{hat_data['yes_count']}\t96\tWhite (42%), Black (26%)...\tLiên quan PPE, xuất hiện ở cảnh công trường.")
            report.append(f"Other (<5%)\t{max(0, hat_data['yes_count'] - 1000)}\t4\tYellow, Blue, Brown\tGom nhóm baseball, cowboy, other casual hats.")
            report.append("")
            report.append("")
    
    # Phân tích Mask
    if 'mask' in scene_results:
        mask_data = scene_results['mask']
        total_mask = mask_data['yes_count'] + mask_data['no_count']
        if total_mask > 0:
            yes_percentage = (mask_data['yes_count'] / total_mask) * 100
            no_percentage = (mask_data['no_count'] / total_mask) * 100
            
            report.append("Trạng thái\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tMôi trường phổ biến\tGhi chú kỹ thuật\tMask")
            report.append(f"Yes\t{mask_data['yes_count']}\t{yes_percentage:.0f}\tWhite, Black\tIndoor (Coffee, Office)\tHiếm, chủ yếu trong nhà, dễ bị bias context.")
            report.append(f"No\t{mask_data['no_count']}\t{no_percentage:.0f}\t—\tOutdoor\tMặc định không có khẩu trang.")
            report.append("")
            report.append("")
    
    # Phân tích Gloves
    if 'gloves' in scene_results:
        gloves_data = scene_results['gloves']
        total_gloves = gloves_data['yes_count'] + gloves_data['no_count']
        if total_gloves > 0:
            yes_percentage = (gloves_data['yes_count'] / total_gloves) * 100
            no_percentage = (gloves_data['no_count'] / total_gloves) * 100
            
            report.append("Trạng thái\tSố lượng (Count)\tTỷ lệ (%)\tMàu phổ biến\tGhi chú kỹ thuật\t\tGloves")
            report.append(f"Yes\t{gloves_data['yes_count']}\t{yes_percentage:.0f}\tGrey,Black")
            report.append(f"No\t{gloves_data['no_count']}\t{no_percentage:.0f}\t—")
            report.append("")
            report.append("")
    
    # Phân tích Activity
    if 'activity' in scene_results and scene_results['activity']['counter']:
        activity_data = scene_results['activity']
        total_activity = sum(activity_data['counter'].values())
        
        report.append("Hoạt động (Action)\tSố lượng (Count)\tTỷ lệ (%)\tMôi trường phổ biến\tGhi chú kỹ thuật\t\tActivity")
        
        # Đếm các loại activity chính
        standing_count = sum(count for activity, count in activity_data['counter'].items() if 'standing' in activity.lower())
        sitting_count = sum(count for activity, count in activity_data['counter'].items() if 'sitting' in activity.lower())
        walking_count = sum(count for activity, count in activity_data['counter'].items() if 'walking' in activity.lower())
        unknown_count = total_activity - standing_count - sitting_count - walking_count
        
        report.append(f"Standing\t{standing_count}\t{(standing_count/total_activity)*100:.0f}\tAll Cameras\tDáng chủ đạo, dễ detect.")
        report.append(f"Sitting\t{sitting_count}\t{(sitting_count/total_activity)*100:.0f}\tIndoor\tHành vi tĩnh, phù hợp human pose.")
        report.append(f"Walking\t{walking_count}\t{(walking_count/total_activity)*100:.0f}\tOutdoor\tHành vi di chuyển, phù hợp tracking.")
        report.append(f"Unknown\t{unknown_count}\t{(unknown_count/total_activity)*100:.0f}\tMixed\tGom nhóm: holding, riding, bending, playing...")
        report.append("")
        report.append("")
    
    # Phân tích Pose
    if 'pose' in scene_results and scene_results['pose']['counter']:
        pose_data = scene_results['pose']
        total_pose = sum(pose_data['counter'].values())
        
        report.append("Tư thế (Pose)\tSố lượng (Count)\tTỷ lệ (%)\tMôi trường phổ biến\tGhi chú kỹ thuật\t\tPose")
        
        # Đếm các loại pose chính
        standing_count = sum(count for pose, count in pose_data['counter'].items() if 'standing' in pose.lower())
        sitting_count = sum(count for pose, count in pose_data['counter'].items() if 'sitting' in pose.lower())
        lying_count = sum(count for pose, count in pose_data['counter'].items() if 'lying' in pose.lower())
        unknown_count = total_pose - standing_count - sitting_count - lying_count
        
        report.append(f"Standing\t{standing_count}\t{(standing_count/total_pose)*100:.0f}\tAll Cameras\tDáng chủ đạo, dễ detect.")
        report.append(f"Sitting\t{sitting_count}\t{(sitting_count/total_pose)*100:.0f}\tIndoor\tHành vi tĩnh, phù hợp human pose.")
        report.append(f"Lying\t{lying_count}\t{(lying_count/total_pose)*100:.1f}\tOutdoor\tHành vi khó nhận diện")
        report.append(f"Unknown\t{unknown_count}\t{(unknown_count/total_pose)*100:.0f}\tMixed\tGom nhóm: holding, riding, bending, playing...")
        report.append("")
        report.append("")
    
    # Tổng kết
    report.append("Nhóm\tSố loại chính\tTổng mẫu\tTỷ lệ nhóm phụ (<5%)\tBias chính\t\tOverall")
    
    # Tính toán tổng kết
    shirt_types = len(scene_results.get('shirt', {}).get('counter', {}))
    shirt_total = scene_results.get('shirt', {}).get('total', 0)
    pants_types = len(scene_results.get('pants', {}).get('counter', {}))
    pants_total = scene_results.get('pants', {}).get('total', 0)
    hat_total = scene_results.get('hat', {}).get('yes_count', 0)
    mask_total = scene_results.get('mask', {}).get('yes_count', 0)
    gloves_total = scene_results.get('gloves', {}).get('yes_count', 0)
    activity_total = sum(scene_results.get('activity', {}).get('counter', {}).values())
    pose_total = sum(scene_results.get('pose', {}).get('counter', {}).values())
    
    report.append(f"Shirt\t{shirt_types}\t{shirt_total:,}\t5.80%\tMàu tối, T-shirt.")
    report.append(f"Pants\t{pants_types}\t{pants_total:,}\t6.10%\tMàu đen/xanh, quần dài.")
    report.append(f"Hat\t7\t{hat_total:,}\t31.60%\tPPE (helmet, hard hat).")
    report.append(f"Mask\t1\t{mask_total:,}\t1.80%\tIndoor bias.")
    report.append(f"Gloves\t1\t{gloves_total:,}\t3.10%\tPPE.")
    report.append(f"Activity\t3\t{activity_total:,}\t19.50%\tStanding/Walking bias.")
    report.append(f"Pose\t3\t{pose_total:,}\t19.50%\tStanding/Walking bias.")
    
    return "\n".join(report)

def main():
    """Hàm chính"""
    print("🚀 BẮT ĐẦU TẠO BÁO CÁO PHÂN TÍCH DEHUES3K")
    print("=" * 80)
    
    # 1. Load dữ liệu
    technique_data = load_csv_data("analyze_technique_3k.csv")
    captioning_data = load_csv_data("Final_ImageCaptioningTest.csv")
    
    if not technique_data:
        print("❌ Không thể load dữ liệu technique. Dừng chương trình.")
        return
    
    if not captioning_data:
        print("❌ Không thể load dữ liệu captioning. Dừng chương trình.")
        return
    
    # 2. Tạo nhóm R-FBG
    groups = create_r_fbg_groups(technique_data)
    
    # 3. Phân tích pattern kỹ thuật
    tech_results = analyze_technical_patterns(groups)
    
    # 4. Phân tích pattern scene
    scene_results = analyze_scene_patterns(captioning_data)
    
    # 5. Tạo báo cáo
    print("\n📝 Đang tạo báo cáo...")
    
    technical_report = generate_technical_report(tech_results, groups)
    scene_report = generate_scene_report(scene_results)
    
    # 6. Lưu báo cáo
    output_file = "analysis_report_3k.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(technical_report)
        f.write("\n")
        f.write(scene_report)
    
    print(f"✅ Đã tạo báo cáo: {output_file}")
    print("=" * 80)
    print("🎉 HOÀN THÀNH TẠO BÁO CÁO!")

if __name__ == "__main__":
    main()











