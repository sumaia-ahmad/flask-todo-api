# 🧪 تجربة Todo API

## 1️⃣ شغّل الـ API أولاً:
```bash
python3 todo_api.py
```

الـ API راح يشتغل على: `http://127.0.0.1:3000`

---

## 2️⃣ جرّب في المتصفح:

### عرض كل المهام:
```
http://127.0.0.1:3000/todos
```

### عرض مهمة رقم 1:
```
http://127.0.0.1:3000/todos/1
```

### عرض المهام المكتملة:
```
http://127.0.0.1:3000/todos/completed
```

### عرض المهام المعلقة:
```
http://127.0.0.1:3000/todos/pending
```

---

## 3️⃣ جرّب POST/PUT/DELETE (Terminal):

### إضافة مهمة جديدة:
```bash
curl -X POST http://127.0.0.1:3000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "تعلم Python", "completed": false}'
```

### تحديث مهمة (تحديد completed = true):
```bash
curl -X PUT http://127.0.0.1:3000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### تحديث عنوان المهمة:
```bash
curl -X PUT http://127.0.0.1:3000/todos/2 \
  -H "Content-Type: application/json" \
  -d '{"title": "بناء API احترافي"}'
```

### حذف مهمة:
```bash
curl -X DELETE http://127.0.0.1:3000/todos/3
```

---

## 4️⃣ الخطوات المقترحة:

1. شغّل الـ API: `python3 todo_api.py`
2. افتح المتصفح: `http://127.0.0.1:3000/`
3. شوف كل المهام: `http://127.0.0.1:3000/todos`
4. جرّب إضافة مهمة (من Terminal بالأمر أعلاه)
5. شوف المهام مرة ثانية - المهمة الجديدة راح تظهر!

---

## 💡 نصائح:

- **GET requests** = تقدر تجربهم في المتصفح مباشرة
- **POST/PUT/DELETE** = تحتاج curl أو Postman
- كل تغيير راح يظهر فوراً!
