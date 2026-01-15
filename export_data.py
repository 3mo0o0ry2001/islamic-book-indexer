import pandas as pd
from sqlalchemy import create_engine

# 1. الاتصال بقاعدة البيانات
DATABASE_URL = "sqlite:///./books_archive.db"
engine = create_engine(DATABASE_URL)

def export_to_excel():
    print("📂 Connecting to database...")
    
    try:
        # 2. قراءة الجدول كله بأمر SQL بسيط وتحويله لـ DataFrame
        query = "SELECT * FROM index_entries"
        df = pd.read_sql(query, engine)
        
        # التأكد إن فيه بيانات
        if df.empty:
            print("⚠️ The database is empty! Process some images first.")
            return

        # 3. حفظ الملف كـ Excel
        output_filename = "Islamic_Books_Index.xlsx"
        df.to_excel(output_filename, index=False)
        
        print(f"\n✅ Success! Exported {len(df)} rows.")
        print(f"📄 File saved as: {output_filename}")
        print("-" * 30)
        # طباعة أول 5 صفوف عشان تشوف شكل الداتا
        print(df.head())

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    export_to_excel()