# WhatsApp E-Commerce AI Agent (وكيل متجر واتساب الذكي)

وكيل ذكي يعمل على واتساب (neonize) ويفهم العميل بالعربي والإنجليزي، ويستخدم Gemini 2.5
لاستدعاء 10 أدوات تتصل بسيرفر متجر FastAPI + SQLite، مع **Multi-Tool Calling** في رسالة واحدة
وسياسة **Zero Hallucination**.

```
WhatsApp (neonize) -> agent.py (Gemini) -> tools.py (10 tools, HTTP) -> backend (FastAPI + SQLite)
```

## هيكل المشروع
```
backend/            سيرفر المتجر (من الريبو المرجعي)
tools.py            الدوال العشر + ربط العميل بالجلسة
agent.py            عقل الوكيل وجلسات sessions_customer[phone]
bot.py              بوت واتساب الحي
chat_simulate.py    محاكي تيرمينال
requirements.txt  .env.example  .gitignore
```

## التثبيت
1. ضع كود الباك إند المرجعي داخل مجلد `backend/` (main.py, models.py, database.py, schemas.py, seed_data.py).
2. بيئة بايثون (3.10+):
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. الإعداد:
   ```bash
   cp .env.example .env             # ثم ضع GEMINI_API_KEY
   ```

## التشغيل
**1) الباك إند**
```bash
cd backend
python seed_data.py                 # مرة واحدة لإنشاء البيانات
uvicorn main:app --reload --port 8000
```
**2) المحاكي (بدون هاتف)** في نافذة ثانية من جذر المشروع:
```bash
python chat_simulate.py
```
جرّب: `شوفلي الكيبورد الميكانيكال والماوس الجيمينج متاحين؟ وضيفلي واحد من كل نوع للسلة واعملي تشيك أوت لعنواني في القاهرة - المعادي`

**3) بوت واتساب الحي**
```bash
python bot.py
```
امسح رمز QR من واتساب: الأجهزة المرتبطة ثم ربط جهاز.

## ملاحظات هندسية
- العميل Gemini مهيأ بـ `http_options={"api_version": "v1beta"}`.
- `customer_name` يُحقن من رقم هاتف الجلسة ولا يراه المودل، فلا يمكن لعميل لمس سلة غيره.
- الأدوات لا ترمي استثناءات، بل تعيد `{"error": ...}` ليشرحها الوكيل بصدق.
- `add_item_to_cart` يتحقق من المخزون قبل الإضافة.
- ملفات `.env` وقواعد البيانات وجلسات واتساب مستبعدة في `.gitignore`.

## افتراضات يجب مطابقتها مع الباك إند
أسماء الحقول (`stock`، و`keyword`، و`in_stock_only`، وبنية جسم الطلبات) مبنية على جدول الأدوات في وثيقة المشروع. إن اختلفت في الريبو المرجعي عدّلها في `tools.py` فقط.
