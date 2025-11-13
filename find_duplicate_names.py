import os
import sys
import datetime # <-- เพิ่ม import นี้

def find_duplicates_by_name(scan_path):
    """
    สแกน Path ที่กำหนด และคืนค่า Dictionary ของไฟล์ที่ชื่อซ้ำ
    'filename.txt': ['path/to/file1.txt', 'path/to/other/file1.txt']
    """
    files_map = {}
    errors_count = 0
    files_scanned = 0
    
    print(f"กำลังสแกน {scan_path} (อาจใช้เวลานาน)...")

    # (followlinks=False เพื่อป้องกันการวนลูปไม่สิ้นสุดใน Symlinks)
    for dirpath, dirnames, filenames in os.walk(scan_path, followlinks=False):
        for filename in filenames:
            files_scanned += 1
            try:
                # สร้าง Path แบบเต็ม
                full_path = os.path.join(dirpath, filename)
                
                # เพิ่มลงในแผนที่
                if filename in files_map:
                    # ถ้าชื่อนี้เคยเจอแล้ว -> เพิ่ม Path เข้าไปใน List
                    files_map[filename].append(full_path)
                else:
                    # ถ้าเจอชื่อนี้ครั้งแรก -> สร้าง List ใหม่
                    files_map[filename] = [full_path]
                    
            except (PermissionError, FileNotFoundError, OSError):
                # ข้ามไฟล์ที่อ่านไม่ได้ (เช่น ไฟล์ระบบ)
                errors_count += 1
                continue

    # สแกนเสร็จแล้ว คืนค่าเฉพาะอันที่ซ้ำ
    duplicate_results = {}
    for filename, paths_list in files_map.items():
        if len(paths_list) > 1:
            duplicate_results[filename] = paths_list
            
    return duplicate_results, files_scanned, errors_count

# --- ส่วนหลักของโปรแกรม (Main Program) ---
if __name__ == "__main__":
    print("--- 🔎 Find Duplicate Filenames Script ---")
    print("สคริปต์นี้จะสแกนหาไฟล์ที่ 'ชื่อเหมือนกัน' (ปลอดภัย - ไม่ลบไฟล์)")

    # 1. ถาม Path
    scan_path = input("ป้อน Path ที่ต้องการสแกน (เช่น D:\\ หรือ C:\\Users\\User): ").strip()
    if not os.path.isdir(scan_path):
        print(f"!! ERROR: ไม่พบ Path '{scan_path}' หรือไม่ใช่โฟลเดอร์")
        sys.exit() # ออกจากโปรแกรม

    print("-" * 30)
    
    # 2. เริ่มสแกน
    duplicates, total_files, errors = find_duplicates_by_name(scan_path)
    
    print("-" * 30)
    print(f"สแกนเสร็จสิ้น (ตรวจสอบ {total_files} ไฟล์, ข้าม {errors} ไฟล์ที่อ่านไม่ได้)")

    # 3. แสดงผล และ [บันทึกลงไฟล์ .txt]
    if not duplicates:
        print("✅ ไม่พบไฟล์ที่ชื่อซ้ำกันเลย")
        sys.exit()
        
    print(f"🔥 พบไฟล์ที่ชื่อซ้ำกัน {len(duplicates)} ชื่อ:")
    
    # --- [ส่วนที่แก้ไขตามคำขอ] ---
    
    # 1. สร้างชื่อไฟล์ Report (เก็บไว้ที่เดียวกับสคริปต์)
    now = datetime.datetime.now()
    timestamp = now.strftime("%Y%m%d_%H%M%S")
    report_filename = f"duplicate_name_report_{timestamp}.txt"
    report_filepath = os.path.join(os.getcwd(), report_filename)

    print(f"กำลังบันทึกผลลัพธ์ลงใน: {report_filepath}")

    # 2. เปิดไฟล์และเริ่มเขียน
    try:
        with open(report_filepath, 'w', encoding='utf-8') as f:
            # 3. เขียน Header สรุป
            f.write(f"--- 🔎 Find Duplicate Filenames Report ---\n")
            f.write(f"Scan Path: {scan_path}\n")
            f.write(f"Scanned: {total_files} files, Skipped: {errors} errors\n")
            f.write(f"Found {len(duplicates)} duplicate names.\n")
            f.write("=" * 40 + "\n\n")

            # 4. วนลูปแสดงผลลัพธ์ (เหมือนเดิม)
            for filename, paths in duplicates.items():
                
                # (พิมพ์ออกจอ Console)
                print(f"\n--- {filename} ({len(paths)} locations) ---")
                
                # (เขียนลงไฟล์ .txt)
                f.write(f"--- {filename} ({len(paths)} locations) ---\n")

                for p in paths:
                    # (พิมพ์ออกจอ Console)
                    print(f"  -> {p}")
                    
                    # (เขียนลงไฟล์ .txt)
                    f.write(f"  -> {p}\n")
                
                f.write("\n") # เว้นบรรทัดในไฟล์

        print("-" * 30)
        print(f"✅ บันทึก Report สำเร็จ!")

    except Exception as e:
        print(f"!! ERROR: ไม่สามารถบันทึกไฟล์ Report ได้: {e}")
    # --- [จบส่วนที่แก้ไข] ---