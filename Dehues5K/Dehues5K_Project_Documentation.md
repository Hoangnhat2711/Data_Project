# 📋 TÀI LIỆU CHI TIẾT DỰ ÁN DEHUES5K

## 🎯 TỔNG QUAN DỰ ÁN

**Tên dự án:** Dehues5K Dataset Processing and Analysis  
**Mục tiêu:** Xử lý và phân tích dataset ảnh với 5,727 ảnh (4,000 train + 1,727 test)  
**Công nghệ:** Python, OpenCV, Pandas, LLaVA Model, Google Colab  
**Thời gian:** Tháng 10/2024  

---

## 📁 CẤU TRÚC THƯ MỤC GOOGLE DRIVE

```
/content/drive/MyDrive/Deheus-Data/Dehues5K/
├── 📊 Data Files
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed.csv (16,646 dòng)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed_ver2.csv (16,646 dòng + 7 cột mới)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed_ver3.csv (16,646 dòng + 9 cột mới)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analyze_technique.csv (5,727 dòng - thông số kỹ thuật)
│   └── /content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/ (5,727 ảnh đã đổi tên)
│       ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/images/ (5,727 ảnh DHS5K_XXXX.jpg)
│       ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/annotations.json
│       └── /content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/dataset_info.json
│
├── 📈 Analysis Reports
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analysis_report.txt (Báo cáo phân tích chi tiết)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/detailed_analysis_report.txt (Báo cáo từ câu mô tả)
│   └── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Summary.txt (Tóm tắt dự án)
│
├── 📊 Excel Reports
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Dehues5K_Analysis_Report.xlsx (Báo cáo Excel chính)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Analysis_Report_From_TXT.xlsx (Chuyển đổi từ txt)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Detailed_Analysis_Report.xlsx (Báo cáo chi tiết)
│   └── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Analysis_Report_Corrected.xlsx (Báo cáo đã sửa)
│
├── 🐍 Processing Scripts
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/calculate_ratios.py (Tính fg_ratio, wh_ratio)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/create_enhanced_csv.py (Tạo CSV nâng cao)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/convert_txt_to_excel.py (Chuyển txt sang Excel)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/export_analysis_to_excel.py (Xuất báo cáo Excel)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/simple_analysis_report.py (Tạo báo cáo phân tích)
│   └── [15+ scripts khác...]
│
├── 📋 Documentation
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Dehues5K_Project_Documentation.md (Tài liệu này)
│   ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Hướng dẫn.txt (Hướng dẫn ban đầu)
│   └── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Hướng dẫn 2.txt (Mẫu báo cáo)
│
└── 📁 Raw Data
    ├── /content/drive/MyDrive/Deheus-Data/Dehues.zip (File gốc)
    ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/train/ (4,000 ảnh train)
    ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/test/ (1,727 ảnh test)
    ├── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Train-yolo/ (Annotations train)
    └── /content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Test-yolo/ (Annotations test)
```

---

## 🔄 QUY TRÌNH XỬ LÝ CHI TIẾT

### **BƯỚC 1: CHUẨN BỊ DỮ LIỆU**

#### 1.1 Giải nén dữ liệu
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/extract_zip.py`
- **Input:** `/content/drive/MyDrive/Deheus-Data/Dehues.zip`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/`
- **Chức năng:** Giải nén file zip với thanh tiến trình

#### 1.2 Xem cấu trúc thư mục
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/tree_viewer.py`
- **Chức năng:** Hiển thị cây thư mục với giới hạn 100 files/thư mục
- **Output:** Cấu trúc thư mục dạng text

### **BƯỚC 2: PHÂN TÍCH DỮ LIỆU GỐC**

#### 2.1 Đếm labels
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/count_labels.py`
- **Input:** 
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Train-yolo/obj_train_data/` (4,000 files)
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Test-yolo/obj_train_data/` (1,727 files)
- **Output:** Thống kê chi tiết labels theo class_id
- **Kết quả:**
  - Train: 14,227 labels (Class 0: 13,069, Class 1: 1,158)
  - Test: 3,573 labels (Class 0: 3,149, Class 1: 424)

### **BƯỚC 3: PHÂN TÍCH NGƯỜI BẰNG LLAVA MODEL**

#### 3.1 Phân tích dataset Train
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analyze_persons_train.py`
- **Input:** 
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Train-yolo/train.txt` (danh sách ảnh)
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Train-yolo/obj_train_data/` (annotations)
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/train_analyze_csv/train_1-1000.csv`
- **Chức năng:** 
  - Chỉ xử lý `class_id = 0` (người)
  - Chuyển đổi YOLO coordinates sang pixel
  - Sử dụng LLaVA model để phân tích thuộc tính
  - Checkpoint mỗi 10 ảnh

#### 3.2 Phân tích dataset Test
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analyze_persons_test.py`
- **Input:** 
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Test-yolo/train.txt` (danh sách ảnh)
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Test-yolo/obj_train_data/` (annotations)
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/test_analyze_csv/test_1-500.csv`
- **Chức năng:** Tương tự train nhưng cho test dataset

### **BƯỚC 4: GHÉP VÀ XỬ LÝ DỮ LIỆU**

#### 4.1 Ghép CSV Train
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/merge_train_ImageCaptioning.py`
- **Input:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/ImageCaptioning_each_part_Train/*.csv`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Train_ImageCaptioning.csv`

#### 4.2 Ghép CSV Test
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/merge_test_ImageCaptioning.py`
- **Input:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/ImageCaptioning_each_part_Test/*.csv`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Test_ImageCaptioning.csv`

#### 4.3 Kiểm tra ảnh thiếu
- **Files:** 
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/check_missing_images.py` (Train)
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/check_missing_test_images.py` (Test)
- **Chức năng:** Tìm các `line_number` bị thiếu

#### 4.4 Tìm tên ảnh thiếu
- **Files:**
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/find_missing_image_names.py` (Train)
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/find_missing_test_image_names.py` (Test)
- **Chức năng:** Lấy tên file ảnh tương ứng với line_number thiếu

#### 4.5 Chèn ảnh thiếu
- **Files:**
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/insert_missing_images.py` (Train)
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/insert_missing_test_images.py` (Test)
- **Chức năng:** Chèn placeholder rows cho ảnh thiếu

### **BƯỚC 5: TẠO DATASET HOÀN CHỈNH**

#### 5.1 Ghép Train và Test
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/merge_train_test_final.py`
- **Input:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Train_ImageCaptioning.csv`, `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Test_ImageCaptioning.csv`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning.csv`
- **Chức năng:** Thêm cột `dataset_type`

#### 5.2 Thêm cột name_converted
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/add_name_converted_column.py`
- **Chức năng:** Tạo tên duy nhất `DHS5K_0001` đến `DHS5K_5727`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed.csv`

#### 5.3 Sửa cột name_converted
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/fix_name_converted_column.py`
- **Chức năng:** Đảm bảo tất cả rows cùng ảnh có cùng name_converted

### **BƯỚC 6: PHÂN TÍCH KỸ THUẬT**

#### 6.1 Tính toán thông số kỹ thuật
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analyze_technique.py`
- **Input:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed.csv`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analyze_technique.csv`
- **Thông số tính:**
  - R-FBG (Ratio Foreground/Background)
  - R-HW (Ratio Height/Width)
  - Pixel Density
  - Hue, Saturation, Brightness (min, max, mean)
  - Mean, Std overall
  - Bounding Box count

#### 6.2 Chuyển đổi YOLO sang COCO
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/convert_yolo_to_coco.py`
- **Input:** YOLO annotations + CSV
- **Output:** 
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/annotations.json`
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/images/` (5,727 ảnh đổi tên)
  - `/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/dataset_info.json`

### **BƯỚC 7: TẠO BÁO CÁO PHÂN TÍCH**

#### 7.1 Báo cáo phân tích chi tiết
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/simple_analysis_report.py`
- **Input:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analyze_technique.csv`, `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed.csv`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analysis_report.txt`
- **Nội dung:**
  - Phân tích theo Pattern by Technical (5 nhóm R-FBG)
  - Phân tích theo Pattern by Scene (Shirt, Pants, Hat, Mask, Gloves, Pose, Activity)
  - Thống kê chi tiết và nhận định

#### 7.2 Trích xuất thông tin chi tiết
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/extract_detailed_info.py`
- **Chức năng:** Trích xuất thông tin từ câu mô tả LLaVA
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_detailed.csv`, `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/detailed_analysis_report.txt`

#### 7.3 Xuất báo cáo Excel
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/export_analysis_to_excel.py`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Dehues5K_Analysis_Report.xlsx`
- **Sheets:** Tổng Quan, Pattern Technical, Pattern Scene, Chi Tiết Dữ Liệu, Ghi Chú

### **BƯỚC 8: TẠO CSV NÂNG CAO**

#### 8.1 Tạo CSV với thông số kỹ thuật
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/create_enhanced_csv.py`
- **Input:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed.csv`, `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analyze_technique.csv`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed_ver2.csv`
- **Cột mới:** pixel_density, hue_mean, sat_mean, val_mean, mean, std, Pattern

#### 8.2 Tính toán tỷ lệ ảnh
- **File:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/calculate_ratios.py`
- **Input:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed_ver2.csv`, `/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/images/`
- **Output:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed_ver3.csv`
- **Cột mới:** fg_ratio, wh_ratio
- **Chạy trên:** Google Colab

---

## 📊 CẤU TRÚC DỮ LIỆU CUỐI CÙNG

### **Final_ImageCaptioning_fixed_ver3.csv (30 cột)**

#### **Cột cơ bản:**
1. `line_number` - Số thứ tự dòng
2. `name_converted` - Tên ảnh đã chuyển đổi (DHS5K_XXXX)
3. `image_filename` - Tên file ảnh gốc
4. `width`, `height` - Kích thước ảnh
5. `person_id` - ID người trong ảnh
6. `bbox_x1`, `bbox_y1`, `bbox_x2`, `bbox_y2` - Tọa độ bounding box

#### **Thuộc tính người:**
7. `hat`, `hat_type`, `hat_color` - Thông tin mũ
8. `mask` - Có đeo khẩu trang không
9. `gloves` - Có đeo găng tay không
10. `shirt`, `pants`, `shoes` - Thông tin trang phục
11. `pose` - Tư thế
12. `activity` - Hoạt động

#### **Phân loại:**
13. `dataset_type` - Train hoặc Test

#### **Thông số kỹ thuật:**
14. `pixel_density` - Mật độ điểm ảnh
15. `hue_mean` - Giá trị Hue trung bình
16. `sat_mean` - Giá trị Saturation trung bình
17. `val_mean` - Giá trị Value/Brightness trung bình
18. `mean` - Giá trị trung bình tổng thể
19. `std` - Độ lệch chuẩn
20. `Pattern` - Nhóm R-FBG (R-FBG_1 đến R-FBG_5)

#### **Tỷ lệ ảnh:**
21. `fg_ratio` - Tỷ lệ foreground/background
22. `wh_ratio` - Tỷ lệ width/height

---

## 🎯 KẾT QUẢ CHÍNH

### **Thống kê Dataset:**
- **Tổng ảnh:** 5,727 (4,000 train + 1,727 test)
- **Tổng người:** 16,646 instances
- **Tổng labels:** 17,800 (16,218 người + 1,582 khác)

### **Phân bố Pattern R-FBG:**
- **R-FBG_4:** 7,898 (47.45%) - Nhóm lớn nhất
- **R-FBG_5:** 5,424 (32.58%) - Nhóm lớn thứ hai
- **R-FBG_3:** 1,979 (11.89%)
- **R-FBG_2:** 1,338 (8.04%)
- **R-FBG_1:** 7 (0.04%) - Nhóm nhỏ nhất

### **Phân tích Scene:**
- **Shirt:** 28.91% black, 12.67% orange, 11.98% red
- **Pants:** 35.83% black, 21.19% blue jeans
- **Hat:** 84.30% không mũ, 12.13% có mũ
- **Mask:** 93.33% không đeo, 3.09% có đeo
- **Pose:** 60.09% standing, 22.37% sitting
- **Activity:** 52.16% standing, 22.49% sitting

---

## 🛠️ CÔNG NGHỆ SỬ DỤNG

### **Python Libraries:**
- `pandas` - Xử lý dữ liệu CSV
- `numpy` - Tính toán số học
- `opencv-python` - Xử lý ảnh
- `PIL` - Thao tác ảnh
- `tqdm` - Thanh tiến trình
- `openpyxl` - Xuất Excel
- `transformers` - LLaVA model

### **Môi trường:**
- **Google Colab** - Chạy LLaVA model
- **Local Python 3.11** - Xử lý dữ liệu
- **Google Drive** - Lưu trữ dữ liệu

### **Model AI:**
- **LLaVA-1.5-7B-HF** - Phân tích thuộc tính người
- **OpenCV** - Phân đoạn ảnh và tính toán kỹ thuật

---

## 📈 Ý NGHĨA VÀ ỨNG DỤNG

### **Nghiên cứu:**
- Dataset đa dạng với 5,727 ảnh chất lượng cao
- Annotations chi tiết cho từng người
- Thông số kỹ thuật đầy đủ cho phân tích

### **Ứng dụng thực tế:**
- **Computer Vision:** Object detection, pose estimation
- **AI Training:** Dataset cho model nhận diện người
- **Data Analysis:** Phân tích pattern và bias trong dữ liệu
- **Research:** Nghiên cứu về PPE, safety, workplace monitoring

### **Đóng góp:**
- Dataset hoàn chỉnh với 30 thuộc tính
- Báo cáo phân tích chi tiết
- Code xử lý có thể tái sử dụng
- Tài liệu hướng dẫn đầy đủ

---

## 🎉 KẾT LUẬN

Dự án Dehues5K đã hoàn thành thành công với:

✅ **Dataset hoàn chỉnh:** 5,727 ảnh với 16,646 instances người  
✅ **Annotations chi tiết:** 30 thuộc tính cho mỗi instance  
✅ **Phân tích kỹ thuật:** Thông số ảnh và pattern recognition  
✅ **Báo cáo đầy đủ:** Text và Excel với insights chi tiết  
✅ **Code tái sử dụng:** 20+ scripts xử lý dữ liệu  
✅ **Tài liệu hoàn chỉnh:** Hướng dẫn và documentation  

**Dự án sẵn sàng cho nghiên cứu và ứng dụng thực tế!** 🚀

---

## 📍 ĐƯỜNG DẪN QUAN TRỌNG NHẤT

### **🎯 Files chính cần sử dụng:**
- **Dataset hoàn chỉnh:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Final_ImageCaptioning_fixed_ver3.csv`
- **Thông số kỹ thuật:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analyze_technique.csv`
- **COCO Dataset:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/`
- **Báo cáo chính:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/analysis_report.txt`
- **Excel Report:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/Dehues5K_Analysis_Report.xlsx`

### **🔧 Scripts quan trọng:**
- **Tính ratios:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/calculate_ratios.py` (Chạy trên Colab)
- **Tạo báo cáo:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/simple_analysis_report.py`
- **Xuất Excel:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/export_analysis_to_excel.py`

### **📁 Thư mục gốc:**
- **Base path:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/Dehues/`
- **Images:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/images/`
- **Annotations:** `/content/drive/MyDrive/Deheus-Data/Dehues5K/COCO_Dataset/annotations.json`

---

*Tài liệu được tạo tự động bởi AI Assistant - Tháng 10/2024*
