import base64
from openai import OpenAI
import os
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_fixed # <--- 1. استيراد مكتبة المحاولة

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 2. الديكوريتور السحري: حاول 3 مرات، وبين كل مرة والتانية استنى ثانيتين
@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def extract_text_from_image(image_path: str):
    """
    أداة بتاخد مسار الصورة وبتبعتها لـ GPT-4o-mini عشان يستخرج النص كـ JSON
    """
    # 1. Encode image to base64
    with open(image_path, "rb") as image_file:
        base64_image = base64.b64encode(image_file.read()).decode('utf-8')

    # 2. Call LLM (The Vision Part)
    response = client.chat.completions.create(
        model="gpt-4o", # تأكدنا إنه الموديل الاقتصادي
        messages=[
            {
                "role": "system",
                "content": "You are an expert archivist. Extract book titles and page numbers from this index image. Return ONLY valid JSON."
            },
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Extract the index data."},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                ]
            }
        ],
        response_format={ "type": "json_object" }
    )
    
    return response.choices[0].message.content