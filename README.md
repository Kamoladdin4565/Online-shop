# Django Shop Project

Bu Django loyihasi e-ticaret uchun yaratilgan.

## O'rnatish

1. Virtual environment yarating:
```bash
python -m venv venv
```

2. Virtual environmentni faollashtiring:
```bash
# Windows uchun:
venv\Scripts\activate

# Linux/Mac uchun:
source venv/bin/activate
```

3. Kerakli paketlarni o'rnating:
```bash
pip install -r requirements.txt
```

4. Environment fayllarini sozlang:
```bash
# env.example faylini .env ga nusxalang
cp env.example .env

# .env faylini o'zgartiring va o'z qiymatlarini kiriting
```

5. Ma'lumotlar bazasini sozlang:
```bash
python manage.py makemigrations
python manage.py migrate
```

6. Superuser yarating:
```bash
python manage.py createsuperuser
```

7. Serverni ishga tushiring:
```bash
python manage.py runserver
```

## Environment Variables

`.env` faylida quyidagi o'zgaruvchilar mavjud:

- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug rejimi (True/False)
- `ALLOWED_HOSTS`: Ruxsat berilgan hostlar
- `DB_*`: Ma'lumotlar bazasi sozlamalari
- `EMAIL_*`: Email sozlamalari (agar kerak bo'lsa)

## Fayl tuzilishi

- `new_project/`: Asosiy Django loyiha papkasi
- `main/`: Asosiy app
- `templates/`: HTML shablonlar
- `assets/`: Static fayllar (CSS, JS, rasmlar)
- `media/`: Foydalanuvchi yuklangan fayllar
- `requirements.txt`: Python paketlari ro'yxati
- `.gitignore`: Git tomonidan e'tiborsiz qoldiriladigan fayllar
- `env.example`: Environment o'zgaruvchilari namunasi

## Eslatma

- `.env` fayli hech qachon Git ga yuklanmasligi kerak
- `env.example` faylini `.env` ga nusxalab, o'z qiymatlarini kiriting
- Ma'lumotlar bazasi sozlamalarini o'z serveringizga moslashtiring 