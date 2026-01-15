import streamlit as st
import requests
import pandas as pd
from sqlalchemy import create_engine
import time
import io # عشان ملف الإكسيل
from thefuzz import process # عشان البحث الذكي

# 1. إعدادات الاتصال
API_URL = "http://127.0.0.1:8000/process-index"
DB_URL = "sqlite:///./books_archive.db"

# إعداد شكل الصفحة
st.set_page_config(page_title="Islamic Book Indexer", page_icon="📚", layout="wide")

# العنوان الرئيسي
st.title("📚 Islamic Heritage Indexer AI")
st.markdown("---")

# تقسيم الشاشة لعمودين
col1, col2 = st.columns([1, 1.5])

# === العمود الأول: رفع الصور ===
with col1:
    st.header("📤 Upload Index Image")
    uploaded_file = st.file_uploader("Choose an image...", type=['png', 'jpg', 'jpeg'])

    if uploaded_file is not None:
        st.image(uploaded_file, caption='Uploaded Image', use_container_width=True)
        
        if st.button("🚀 Process Image"):
            with st.spinner('🤖 AI is reading the index...'):
                try:
                    # تجهيز الملف للإرسال
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    response = requests.post(API_URL, files=files)
                    
                    if response.status_code == 200:
                        st.success("✅ Done! Data extracted & saved.")
                        result = response.json()
                        
                        # عرض النتيجة اللحظية
                        data = result.get('data', {}).get('index', [])
                        if data:
                            st.dataframe(data)
                        else:
                            st.warning("No text found in this image.")
                        
                        # تحديث الصفحة أوتوماتيك
                        time.sleep(1.5)
                        st.rerun()
                        
                    else:
                        st.error(f"Error {response.status_code}: {response.text}")
                except Exception as e:
                    st.error(f"Connection Error: {e}. Is the server running?")

# === العمود الثاني: عرض قاعدة البيانات ===
with col2:
    header_col1, header_col2 = st.columns([2, 1])
    with header_col1:
        st.header("🗄️ Archived Database")
    with header_col2:
        if st.button("🔄 Refresh Data"):
            st.rerun()

    try:
        # قراءة الداتابيز
        engine = create_engine(DB_URL)
        df = pd.read_sql("SELECT * FROM index_entries ORDER BY id DESC", engine)
        
        # --- ميزة 1: البحث الذكي (Fuzzy Search) ---
        search_term = st.text_input("🔍 Smart Search (Finds partial matches):")
        
        if search_term and not df.empty:
            # استخدام مكتبة thefuzz للبحث عن أقرب النصوص
            all_titles = df['title'].astype(str).tolist()
            # هات كل النتائج اللي نسبة التشابه فيها أكبر من 60%
            matches = process.extractBests(search_term, all_titles, score_cutoff=60, limit=20)
            
            if matches:
                matched_titles = [m[0] for m in matches]
                # فلتر الجدول بناء على النتائج دي
                df = df[df['title'].isin(matched_titles)]
                st.caption(f"🎯 Found {len(df)} matches for '{search_term}'")
            else:
                st.warning("No close matches found.")
                df = pd.DataFrame() # جدول فاضي

        # عرض الجدول
        st.dataframe(df, use_container_width=True, height=500)
        
        # --- ميزة 2: زرار تحميل الإكسيل ---
        if not df.empty:
            buffer = io.BytesIO()
            # بنستخدم xlsxwriter عشان نكتب الملف في الميموري
            with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
                df.to_excel(writer, index=False, sheet_name='Archived Books')
                
            st.download_button(
                label="📥 Download Data as Excel",
                data=buffer.getvalue(),
                file_name="islamic_books_index.xlsx",
                mime="application/vnd.ms-excel"
            )
            
        # عرض الإحصائيات
        st.info(f"📊 Total Entries Displayed: {len(df)}")
        
    except Exception as e:
        st.info("No database found yet. Process some images first!")