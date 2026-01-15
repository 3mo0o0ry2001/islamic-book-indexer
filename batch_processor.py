import os
import requests
import time

# 1. إعدادات المصنع
INPUT_FOLDER = "input_images"
API_URL = "http://127.0.0.1:8000/process-index"
SUPPORTED_EXTENSIONS = ('.png', '.jpg', '.jpeg', '.webp')

def process_batch():
    # التأكد إن الفولدر موجود
    if not os.path.exists(INPUT_FOLDER):
        print(f"❌ Error: Folder '{INPUT_FOLDER}' not found!")
        print("👉 Please create the folder and put some images in it.")
        return

    # جلب قائمة الصور
    image_files = [f for f in os.listdir(INPUT_FOLDER) if f.lower().endswith(SUPPORTED_EXTENSIONS)]
    
    if not image_files:
        print(f"⚠️ No images found in '{INPUT_FOLDER}'.")
        return

    print(f"🚀 Found {len(image_files)} books to index. Starting production line...\n")

    # الدوران على الصور واحدة واحدة
    for index, filename in enumerate(image_files, 1):
        file_path = os.path.join(INPUT_FOLDER, filename)
        print(f"[{index}/{len(image_files)}] Processing: {filename}...", end=" ", flush=True)

        try:
            # إرسال الصورة للـ API
            with open(file_path, 'rb') as f:
                start_time = time.time()
                response = requests.post(API_URL, files={"file": f})
                end_time = time.time()

            # التحقق من النتيجة
            if response.status_code == 200:
                result = response.json()
                item_count = len(result.get('data', {}).get('index', []))
                duration = round(end_time - start_time, 2)
                print(f"✅ Done in {duration}s (Extracted {item_count} entries)")
            else:
                print(f"❌ Failed (Status: {response.status_code})")
                print(response.text)

        except Exception as e:
            print(f"⚠️ Error: {e}")

    print("\n🎉 All tasks completed! Check 'books_archive.db' for data.")

if __name__ == "__main__":
    process_batch()