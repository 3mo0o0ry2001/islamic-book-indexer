# agent.py
import json
from tools.ocr_tools import extract_text_from_image
# هنا ممكن نضيف import لأدوات قاعدة البيانات

class IndexingAgent:
    def __init__(self):
        self.system_prompt = "You are a specialized AI for Islamic Heritage digitization."

    def process_book_index(self, image_path: str):
        # 1. تشغيل أداة الرؤية
        print(f"👀 Agent is reading: {image_path}")
        raw_json = extract_text_from_image(image_path)
        
        # 2. التحقق والتنظيف (ممكن نضيف خطوة هنا لو الـ JSON فيه مشاكل)
        data = json.loads(raw_json)
        
        # 3. (اختياري) حفظ في الداتابيز
        # save_to_db(data)
        
        return {"status": "success", "data": data}

# تجربة سريعة
if __name__ == "__main__":
    agent = IndexingAgent()
    # نتيجة التجربة
    # print(agent.process_book_index("test_image.jpg"))