#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analyze Persons in Dehues5K Test Dataset using LLaVA
Xử lý từng ảnh theo thứ tự trong test.txt
"""

import os
import json
import time
import numpy as np
from PIL import Image
import torch
import random
import matplotlib.pyplot as plt
import matplotlib.patches as patches

device = "cuda" if torch.cuda.is_available() else "cpu"
processor = None
model = None

def load_model(model_name="llava-hf/llava-1.5-7b-hf", cache_dir=None):
    """Hàm tải model và processor cho LLaVA với cache trên Drive"""
    global processor, model
    
    if model is not None and processor is not None:
        print("✅ LLaVA model already loaded in memory. Skipping model loading.\n")
        return True
    
    print("⏳ Loading LLaVA model...")
    start_load = time.time()

    # Setup cache directory
    if cache_dir:
        os.environ['TRANSFORMERS_CACHE'] = cache_dir
        os.environ['HF_HOME'] = cache_dir
        
        # Tạo cache folder nếu chưa có
        if not os.path.exists(cache_dir):
            print(f"📁 Creating cache folder: {cache_dir}")
            os.makedirs(cache_dir, exist_ok=True)
        else:
            print(f"📂 Using existing cache folder: {cache_dir}")
    
    from transformers import LlavaProcessor, LlavaForConditionalGeneration

    try:
        # Kiểm tra xem model đã có trong cache chưa
        model_cache_path = os.path.join(cache_dir, "models--llava-hf--llava-1.5-7b-hf") if cache_dir else None
        using_cache = model_cache_path and os.path.exists(model_cache_path)
        
        if using_cache:
            print(f"💾 Found cached model, loading from cache...")
        else:
            print(f"📥 Model not in cache, downloading from HuggingFace...")
            print(f"⚠️  First time download may take 10-15 minutes!")
        
        # Load processor
        print(f"🔄 Loading processor...")
        processor = LlavaProcessor.from_pretrained(
            model_name, 
            cache_dir=cache_dir,
            local_files_only=False  # Cho phép download nếu chưa có
        )
        print(f"✅ Processor loaded")
        
        # Load model
        print(f"🔄 Loading model...")
        model = LlavaForConditionalGeneration.from_pretrained(
            model_name,
            torch_dtype=torch.float16,
            low_cpu_mem_usage=True,
            cache_dir=cache_dir,
            local_files_only=False  # Cho phép download nếu chưa có
        )
        print(f"✅ Model loaded")
        
        # Move to device
        print(f"🚀 Moving model to {device}...")
        model.to(device)
        
        load_time = time.time() - start_load
        
        if using_cache:
            print(f"✅ LLaVA model loaded from cache in {load_time:.2f} seconds")
        else:
            print(f"✅ LLaVA model downloaded and loaded in {load_time:.2f} seconds")
            print(f"💾 Model saved to cache: {cache_dir}")
            print(f"💡 Next time you run, model will load much faster!\n")
        
        return True
        
    except Exception as e:
        print(f"❌ Error loading LLaVA model: {e}")
        print(f"💡 Troubleshooting tips:")
        print(f"   - Check internet connection (needed for first-time download)")
        print(f"   - Ensure sufficient disk space (~14GB for model)")
        print(f"   - Verify cache directory is writable")
        return False

def query_model(pil_img, question):
    """Hàm gửi một câu hỏi cụ thể đến mô hình và nhận câu trả lời."""
    if model is None or processor is None:
        print("❌ Model or processor not loaded. Cannot generate answer.")
        return "Model not loaded"
    
    prompt = f"USER: <image>\n{question}\nASSISTANT:"
    inputs = processor(text=prompt, images=pil_img, return_tensors="pt").to(device, torch.float16)
    with torch.no_grad():
        generated_ids = model.generate(**inputs, max_new_tokens=100)
    answer = processor.decode(generated_ids[0], skip_special_tokens=True)
    if "ASSISTANT:" in answer:
        answer = answer.split("ASSISTANT:")[-1].strip()
    return answer.strip()

def generate_person_caption(person_crop):
    """Hàm mô tả một người trong ảnh crop bằng cách hỏi từng câu một."""
    if model is None or processor is None:
        print("❌ Model or processor not loaded. Cannot generate caption.")
        return {
            "hat": "Model not loaded", "hat_type": "Model not loaded", "hat_color": "Model not loaded",
            "mask": "Model not loaded", "gloves": "Model not loaded", "shirt": "Model not loaded",
            "pants": "Model not loaded", "shoes": "Model not loaded", "pose": "Model not loaded",
            "activity": "Model not loaded"
        }

    # 1. Hỏi về mũ
    hat_question = "Is this person wearing a hat or helmet? Answer with 'yes' or 'no' only."
    hat_response = query_model(person_crop, hat_question)
    hat = "yes" if "yes" in hat_response.lower() else "no"

    hat_type = "unknown"
    hat_color = "unknown"
    if hat == "yes":
        hat_type_question = "What type of hat or helmet is the person wearing? Describe the type only."
        hat_type_response = query_model(person_crop, hat_type_question)
        hat_type = hat_type_response if hat_type_response else "unknown"

        hat_color_question = "What color is the hat or helmet? Describe the color only."
        hat_color_response = query_model(person_crop, hat_color_question)
        hat_color = hat_color_response if hat_color_response else "unknown"

    # 2. Hỏi về mặt nạ
    mask_question = "Is this person wearing a mask? Answer with 'yes' or 'no' only."
    mask_response = query_model(person_crop, mask_question)
    mask = "yes" if "yes" in mask_response.lower() else "no"

    # 3. Hỏi về găng tay
    gloves_question = "Is this person wearing gloves? Answer with 'yes' or 'no' only."
    gloves_response = query_model(person_crop, gloves_question)
    gloves = "yes" if "yes" in gloves_response.lower() else "no"

    # 4. Hỏi về áo
    shirt_question = "What type of shirt is the person wearing? Describe the type and color if visible."
    shirt_response = query_model(person_crop, shirt_question)
    shirt = shirt_response if shirt_response else "unknown"

    # 5. Hỏi về quần
    pants_question = "What type of pants is the person wearing? Describe the type and color if visible."
    pants_response = query_model(person_crop, pants_question)
    pants = pants_response if pants_response else "unknown"

    # 6. Hỏi về giày
    shoes_question = "What type of shoes is the person wearing? Describe the type and color if visible."
    shoes_response = query_model(person_crop, shoes_question)
    shoes = shoes_response if shoes_response else "unknown"

    # 7. Hỏi về tư thế
    pose_question = "What is the person's pose? Answer with 'standing', 'sitting', 'lying', or 'unknown'."
    pose_response = query_model(person_crop, pose_question)
    pose = pose_response if pose_response in ["standing", "sitting", "lying"] else "unknown"

    # 8. Hỏi về hoạt động
    activity_question = "What is the person doing? Describe their activity briefly."
    activity_response = query_model(person_crop, activity_question)
    activity = activity_response if activity_response else "unknown"

    return {
        "hat": hat,
        "hat_type": hat_type,
        "hat_color": hat_color,
        "mask": mask,
        "gloves": gloves,
        "shirt": shirt,
        "pants": pants,
        "shoes": shoes,
        "pose": pose,
        "activity": activity
    }

def parse_yolo_annotation(txt_path, img_width, img_height):
    """
    Parse YOLO annotation file (.txt) và convert sang absolute coordinates
    CHỈ LẤY LABEL 0 (NGƯỜI)
    
    YOLO format: class_id center_x center_y width height (normalized 0-1)
    Convert to: x1, y1, x2, y2 (absolute pixels)
    """
    bboxes = []
    
    if not os.path.exists(txt_path):
        return bboxes
    
    try:
        with open(txt_path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                parts = line.split()
                if len(parts) >= 5:
                    class_id = int(parts[0])
                    
                    # CHỈ LẤY LABEL 0 (NGƯỜI)
                    if class_id == 0:
                        center_x = float(parts[1])
                        center_y = float(parts[2])
                        width = float(parts[3])
                        height = float(parts[4])
                        
                        # Convert normalized coordinates to absolute pixels
                        abs_x_center = center_x * img_width
                        abs_y_center = center_y * img_height
                        abs_width = width * img_width
                        abs_height = height * img_height
                        
                        # Convert center+size to x1,y1,x2,y2
                        x1 = abs_x_center - abs_width / 2
                        y1 = abs_y_center - abs_height / 2
                        x2 = abs_x_center + abs_width / 2
                        y2 = abs_y_center + abs_height / 2
                        
                        bboxes.append({
                            'class_id': class_id,
                            'bbox': [x1, y1, x2, y2]
                        })
    except Exception as e:
        print(f"⚠️ Error parsing YOLO annotation {txt_path}: {e}")
    
    return bboxes

def read_test_txt(test_txt_path):
    """
    Đọc file test.txt và trả về danh sách tên file ảnh
    """
    image_files = []
    
    if not os.path.exists(test_txt_path):
        print(f"❌ File test.txt not found: {test_txt_path}")
        return image_files
    
    try:
        with open(test_txt_path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                # Lấy tên file từ đường dẫn
                # VD: data/obj_train_data/test_D01_20250806125835_000043.jpg
                # -> test_D01_20250806125835_000043.jpg
                filename = os.path.basename(line)
                image_files.append(filename)
    except Exception as e:
        print(f"❌ Error reading test.txt: {e}")
    
    return image_files

def process_single_image(image_filename, line_number, images_folder, annotations_folder):
    """
    Xử lý một ảnh và trả về danh sách rows:
    - image_filename: Tên file ảnh
    - line_number: Số thứ tự dòng trong test.txt
    - images_folder: Thư mục chứa ảnh
    - annotations_folder: Thư mục chứa YOLO annotations
    Returns: List of rows (dictionaries)
    """
    # Đường dẫn ảnh
    img_path = os.path.join(images_folder, image_filename)
    
    if not os.path.exists(img_path):
        print(f"⚠️ Image not found: {img_path}")
        return None
    
    # Đọc ảnh để lấy kích thước
    try:
        pil_img = Image.open(img_path).convert("RGB")
        img_width, img_height = pil_img.size
    except Exception as e:
        print(f"⚠️ Error reading image {image_filename}: {e}")
        return None
    
    # Đường dẫn annotation tương ứng
    annotation_filename = os.path.splitext(image_filename)[0] + ".txt"
    annotation_path = os.path.join(annotations_folder, annotation_filename)
    
    # Parse YOLO annotations
    bboxes = parse_yolo_annotation(annotation_path, img_width, img_height)
    
    print(f"▶ Processing image [{line_number}]: {image_filename}")
    print(f"   📏 Size: {img_width}x{img_height}")
    print(f"   👥 Found {len(bboxes)} persons in annotations")
    
    # Xử lý từng person
    all_rows = []
    
    if len(bboxes) == 0:
        # Không có person nào
        row = {
            "line_number": line_number,
            "image_filename": image_filename,
            "width": img_width,
            "height": img_height,
            "person_id": None,
            "bbox_x1": None, "bbox_y1": None, "bbox_x2": None, "bbox_y2": None,
            "hat": "No person detected", "hat_type": "No person detected", "hat_color": "No person detected",
            "mask": "No person detected", "gloves": "No person detected", "shirt": "No person detected",
            "pants": "No person detected", "shoes": "No person detected", "pose": "No person detected",
            "activity": "No person detected"
        }
        all_rows.append(row)
    else:
        # Xử lý từng person
        for person_idx, bbox_info in enumerate(bboxes):
            x1, y1, x2, y2 = bbox_info['bbox']
            
            # Đảm bảo tọa độ hợp lệ
            x1, y1, x2, y2 = float(x1), float(y1), float(x2), float(y2)
            
            if x1 < x2 and y1 < y2 and x1 >= 0 and y1 >= 0 and x2 <= img_width and y2 <= img_height:
                # Crop person
                person_crop = pil_img.crop((x1, y1, x2, y2))
                
                # Analyze person
                person_details = generate_person_caption(person_crop)
                
                row = {
                    "line_number": line_number,
                    "image_filename": image_filename,
                    "width": img_width,
                    "height": img_height,
                    "person_id": person_idx,
                    "bbox_x1": x1, "bbox_y1": y1, "bbox_x2": x2, "bbox_y2": y2,
                    **person_details
                }
                all_rows.append(row)
                
                print(f"     👤 Person {person_idx} | Hat: {person_details.get('hat')}, Activity: {person_details.get('activity')}")
            else:
                print(f"     ⚠️ Invalid bbox: [{x1}, {y1}, {x2}, {y2}]")
    
    print(f"✅ Processed {len(all_rows)} rows for image [{line_number}]")
    print("-" * 60)
    
    return all_rows

def save_to_csv(rows, csv_path, append=True):
    """Ghi rows vào CSV file"""
    import pandas as pd
    if rows:
        df = pd.DataFrame(rows)
        df.to_csv(csv_path, mode='a' if append else 'w', header=not append, index=False)

def main():
    """Hàm main"""
    # Đường dẫn cho Test dataset
    base_folder = "/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues"
    
    # Thư mục ảnh test
    images_folder = os.path.join(base_folder, "test")
    
    # Thư mục annotations test
    annotations_folder = os.path.join(base_folder, "Test-yolo", "obj_train_data")
    
    # File test.txt (theo Hướng dẫn.txt, file này có tên train.txt trong Test-yolo/)
    test_txt_path = os.path.join(base_folder, "Test-yolo", "train.txt")
    
    # Tạo folder output cho CSV
    output_folder = os.path.join(base_folder, "test_analyze_csv")
    os.makedirs(output_folder, exist_ok=True)
    
    # Tạo folder con cho Analyze_part (checkpoint mỗi 10 ảnh)
    analyze_part_folder = os.path.join(output_folder, "Analyze_part")
    os.makedirs(analyze_part_folder, exist_ok=True)
    
    # ========================================================================
    # ⚙️  CẤU HÌNH XỬ LÝ - Thay đổi START_LINE và END_LINE ở đây!
    # ========================================================================
    START_LINE = 1       # Dòng bắt đầu trong test.txt
    END_LINE = 500      # Dòng kết thúc trong test.txt
    CHECKPOINT_INTERVAL = 10  # Cứ mỗi 10 ảnh thì lưu checkpoint CSV
    # ========================================================================
    
    # ========================================================================
    # 🤖 CẤU HÌNH MODEL - Lưu tạm trong RAM Colab (không lưu Drive)
    # ========================================================================
    model_name = "llava-hf/llava-1.5-7b-hf"
    
    # Lưu tạm trong /tmp của Colab (tự động xóa khi session kết thúc)
    cache_dir = "/tmp/huggingface_cache"
    
    # Nếu muốn lưu Drive thay vì RAM, uncomment dòng dưới:
    # cache_dir = "/content/drive/MyDrive/Deheus-Data/huggingface_cache"
    # ========================================================================
    
    # File CSV output - đặt tên động theo START_LINE và END_LINE
    output_csv_filename = f"test_{START_LINE}-{END_LINE}.csv"
    output_csv_path = os.path.join(output_folder, output_csv_filename)
    
    print("=" * 80)
    print("🎯 PERSON ANALYSIS - TEST DATASET")
    print("=" * 80)
    print(f"📁 Images folder: {images_folder}")
    print(f"📋 Test.txt: {test_txt_path}")
    print(f"📊 Annotations folder: {annotations_folder}")
    print(f"📂 Output folder: {output_folder}")
    print(f"💾 Output CSV: {output_csv_path}")
    print(f"📦 Checkpoint folder: {analyze_part_folder}")
    print(f"🤖 Model cache: {cache_dir}")
    print(f"🔢 Processing lines: {START_LINE} to {END_LINE}")
    print("=" * 80)
    print()
    
    # Load model
    model_loaded = load_model(model_name, cache_dir)
    if not model_loaded:
        print("❌ Failed to load model. Exiting.")
        return
    
    # Đọc danh sách ảnh từ test.txt
    print("📖 Reading test.txt...")
    image_files = read_test_txt(test_txt_path)
    print(f"✅ Found {len(image_files)} images in test.txt")
    
    if len(image_files) == 0:
        print("❌ No images found in test.txt")
        return
    
    # Chỉ lấy phần từ START_LINE đến END_LINE
    image_files = image_files[START_LINE-1:END_LINE]
    print(f"📋 Processing subset: lines {START_LINE} to {END_LINE} ({len(image_files)} images)")
    
    # Kiểm tra ảnh đã xử lý
    processed_lines = set()
    if os.path.exists(output_csv_path):
        try:
            import pandas as pd
            df_existing = pd.read_csv(output_csv_path)
            if 'line_number' in df_existing.columns:
                processed_lines = set(df_existing['line_number'].dropna().astype(int).tolist())
                print(f"📋 Found {len(processed_lines)} already processed images")
        except:
            pass
    
    # Tạo CSV header nếu chưa có
    if not os.path.exists(output_csv_path):
        import pandas as pd
        header = {
            "line_number": pd.Series(dtype='int'),
            "image_filename": pd.Series(dtype='object'),
            "width": pd.Series(dtype='int'),
            "height": pd.Series(dtype='int'),
            "person_id": pd.Series(dtype='int'),
            "bbox_x1": pd.Series(dtype='float'), "bbox_y1": pd.Series(dtype='float'),
            "bbox_x2": pd.Series(dtype='float'), "bbox_y2": pd.Series(dtype='float'),
            "hat": pd.Series(dtype='object'), "hat_type": pd.Series(dtype='object'), "hat_color": pd.Series(dtype='object'),
            "mask": pd.Series(dtype='object'),
            "gloves": pd.Series(dtype='object'),
            "shirt": pd.Series(dtype='object'),
            "pants": pd.Series(dtype='object'),
            "shoes": pd.Series(dtype='object'),
            "pose": pd.Series(dtype='object'),
            "activity": pd.Series(dtype='object'),
        }
        df_header = pd.DataFrame(header, index=[0])
        df_header.drop(index=0).to_csv(output_csv_path, index=False)
        print(f"💾 Created CSV file with headers")
    
    # Xử lý từng ảnh
    print(f"\n🚀 Starting processing {len(image_files)} images (lines {START_LINE}-{END_LINE})...")
    print(f"💾 Checkpoint every {CHECKPOINT_INTERVAL} images → Analyze_part folder")
    print()
    
    total_start_time = time.time()
    processed_count = 0
    total_people = 0
    
    # Buffer để lưu checkpoint
    checkpoint_buffer = []
    checkpoint_start = START_LINE
    
    for idx, image_filename in enumerate(image_files, start=START_LINE):
        # Bỏ qua nếu đã xử lý
        if idx in processed_lines:
            print(f"⏭️ Skipping [{idx}]: {image_filename} (already processed)")
            continue
        
        # Xử lý ảnh
        rows = process_single_image(
            image_filename, 
            idx,
            images_folder,
            annotations_folder
        )
        
        if rows is not None and len(rows) > 0:
            processed_count += 1
            total_people += len(rows)
            
            # Ghi vào file chính
            save_to_csv(rows, output_csv_path, append=True)
            
            # Thêm vào checkpoint buffer
            checkpoint_buffer.extend(rows)
            
            # Checkpoint mỗi CHECKPOINT_INTERVAL ảnh
            if processed_count % CHECKPOINT_INTERVAL == 0:
                checkpoint_end = idx
                checkpoint_filename = f"{checkpoint_start}-{checkpoint_end}.csv"
                checkpoint_path = os.path.join(analyze_part_folder, checkpoint_filename)
                
                # Ghi checkpoint (mode 'w' để tạo file mới)
                save_to_csv(checkpoint_buffer, checkpoint_path, append=False)
                
                print(f"💾 Checkpoint saved: {checkpoint_filename} ({len(checkpoint_buffer)} rows)")
                
                # Reset buffer
                checkpoint_buffer = []
                checkpoint_start = idx + 1
        
        # Progress update
        if processed_count % 10 == 0:
            print(f"📊 Progress: {processed_count}/{len(image_files)} images processed")
    
    # Ghi checkpoint cuối cùng nếu còn dữ liệu
    if checkpoint_buffer:
        checkpoint_end = START_LINE + len(image_files) - 1
        checkpoint_filename = f"{checkpoint_start}-{checkpoint_end}.csv"
        checkpoint_path = os.path.join(analyze_part_folder, checkpoint_filename)
        save_to_csv(checkpoint_buffer, checkpoint_path, append=False)
        print(f"💾 Final checkpoint saved: {checkpoint_filename} ({len(checkpoint_buffer)} rows)")
    
    # Tổng kết
    total_elapsed = time.time() - total_start_time
    print()
    print("=" * 80)
    print("🏁 PROCESSING COMPLETED")
    print("=" * 80)
    print(f"📊 Range processed: Lines {START_LINE} to {END_LINE}")
    print(f"⏱️  Total time: {total_elapsed:.2f}s")
    print(f"✅ Processed: {processed_count} images")
    print(f"👥 Total people analyzed: {total_people}")
    print(f"📂 Output folder: {output_folder}")
    print(f"💾 Results saved to: {output_csv_path}")
    print("=" * 80)

if __name__ == "__main__":
    main()
