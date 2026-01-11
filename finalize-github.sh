#!/bin/bash
set -e

echo "📋 إنشاء الملفات الأساسية للمشروع..."
echo ""

# 1. عرض محتويات الملفات الموجودة
echo "=== محتوى requirements.txt ==="
cat requirements.txt
echo ""

echo "=== محتوى src/api/app.py (أول 30 سطر) ==="
head -30 src/api/app.py
echo ""

echo "=== محتوى docker/compose/docker-compose.yml (أول 30 سطر) ==="
head -30 docker/compose/docker-compose.yml
echo ""

echo "=== محتوى src/services/admin_app.py ==="
cat src/services/admin_app.py
echo ""

echo "=== محتوى src/services/auth_app.py ==="
cat src/services/auth_app.py
echo ""

echo "=== محتوى src/services/apk_server.py ==="
cat src/services/apk_server.py
echo ""

echo "=== محتوى src/services/analytics_app.py ==="
cat src/services/analytics_app.py
echo ""

echo "=== محتوى Dockerfile ==="
cat docker/Dockerfile
echo ""

echo "=== محتوى mdm_integration_test.py (أول 50 سطر) ==="
head -50 mdm_integration_test.py 2>/dev/null || echo "Not found"
echo ""

echo "=== محتوى dashboard/index.html (أول 30 سطر) ==="
head -30 dashboard/index.html 2>/dev/null || echo "Not found"
echo ""

echo "✅ جميع الملفات جاهزة للعرض"

