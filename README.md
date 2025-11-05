#  Event Management System

## 📖 نظرة عامة
نظام إدارة الفعاليات (Event Management System) هو تطبيق ويب متكامل مبني باستخدام Django، يهدف إلى تسهيل تنظيم الفعاليات، التسجيل فيها، وإدارتها بشكل احترافي.
يوفر النظام واجهة تفاعلية وسهلة الاستخدام مع دعم لأنواع مختلفة من المستخدمين وصلاحيات متقدمة للتحكم في الأحداث.

## ✨ المميزات
- نظام تسجيل دخول وتسجيل حساب جديد بعدة أنواع (منظّم، مشارك، مشرف).

- إمكانية إنشاء وإدارة الفعاليات (إضافة، تعديل، حذف).

- عرض تفاصيل كل فعالية مع تاريخها وموقعها ووصفها.

- نظام أدوار وصلاحيات مختلف لكل مستخدم.

- واجهة مستخدم ديناميكية مبنية باستخدام HTML, CSS, JavaScript.

- تصميم مستجيب (Responsive Design) يدعم العرض على الأجهزة المختلفة.

## 🛠️ التقنيات المستخدمة
- Framework: Django

- Frontend: HTML, CSS, JavaScript

- Database: SQLite (قابلة للتبديل إلى PostgreSQL أو MySQL)

- Authentication: نظام تسجيل دخول/خروج مبني على Django Auth

- Templates: Django Template Engine

## ⚡ التثبيت السريع

```bash
# استنساخ المشروع
git clone https://github.com/Amer-Tawfiq/EventManagementSystem.git
cd EventManagementSystem

# تفعيل البيئة الافتراضية (اختياري)
python -m venv venv
source venv/bin/activate   # على macOS/Linux
venv\Scripts\activate      # على Windows

# تثبيت المتطلبات
pip install -r requirements.txt

# تشغيل المشروع
python manage.py runserver