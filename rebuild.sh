#!/bin/bash
set -e

echo "🔄 إعادة بناء المشروع MDM..."
echo ""

# 1. عرض الملفات الموجودة
echo "=== الملفات الموجودة ==="
ls -la
echo ""

# 2. عرض محتوى الـ Dockerfile
echo "=== Dockerfile ==="
cat Dockerfile
echo ""

# 3. عرض محتوى app.py (الملف الرئيسي)
echo "=== app.py (أول 50 سطر) ==="
head -50 app.py 2>/dev/null || echo "app.py not found"
echo ""

# 4. محتوى api_server.py
echo "=== api_server.py (أول 50 سطر) ==="
head -50 api_server.py 2>/dev/null || echo "api_server.py not found"
echo ""

# 5. حجم الملفات
echo "=== حجم الملفات ==="
du -sh * 2>/dev/null
echo ""

# 6. قائمة كاملة بجميع الملفات
echo "=== قائمة كاملة بالملفات ==="
find . -type f | sort
