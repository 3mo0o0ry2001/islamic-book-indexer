from fastapi import FastAPI, UploadFile, File
from agent import IndexingAgent
import shutil
import os
# استيراد ملف الداتابيز اللي لسه عاملينه
from database import init_db, SessionLocal, IndexEntry 

app = FastAPI(title="Islamic Book Indexer AI")
agent = IndexingAgent()

# تشغيل الداتابيز عند البداية
@app.on_event("startup")
def on_startup():
    init_db()

@app.post("/process-index")
async def process_index_image(file: UploadFile = File(...)):
    temp_filename = f"temp_{file.filename}"
    with open(temp_filename, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    try:
        # 1. الـ Agent يشتغل
        print("🤖 Agent is thinking...")
        result = agent.process_book_index(temp_filename)
        
        # 2. نحفظ النتيجة في الداتابيز
        if result.get("status") == "success":
            print("🚀 Saving to database...")
            db = SessionLocal()
            try:
                entries_list = result['data'].get('index', [])
                for item in entries_list:
                    new_entry = IndexEntry(
                        title=item['title'],
                        page=str(item['page']),
                        source_image=file.filename
                    )
                    db.add(new_entry)
                db.commit()
                print("✅ Saved successfully!")
            except Exception as e:
                print(f"⚠️ Database Error: {e}")
            finally:
                db.close()

        return result
    finally:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)