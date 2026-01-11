#!/bin/bash

echo "🔧 تشخيص المشاكل..."
echo ""

echo "=== Nginx Proxy Logs ==="
docker logs --tail 50 mdm-nginx-proxy
echo ""

echo "=== API Server Logs ==="
docker logs --tail 50 mdm-api-server
echo ""

echo "=== APK Server Logs ==="
docker logs --tail 20 mdm-apk-server
echo ""

echo "=== Auth Server Logs ==="
docker logs --tail 20 mdm-auth-server
echo ""

echo "=== Admin Dashboard Logs ==="
docker logs --tail 20 mdm-admin-dashboard
echo ""

echo "=== Analytics Server Logs ==="
docker logs --tail 20 mdm-analytics-server
echo ""

echo "=== Network Test ==="
docker exec mdm-api-server curl -v http://localhost:8080/api/health 2>&1 | head -30
echo ""

echo "=== Files Check ==="
docker exec mdm-api-server ls -la /app/ 2>/dev/null || echo "App directory not found"
