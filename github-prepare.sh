#!/bin/bash
set -e

echo "🎯 تحضير المشروع للرفع على GitHub..."
echo ""

# 1. إنشاء البنية المنظمة
echo "📁 إنشاء البنية المنظمة..."
mkdir -p src/{api,services,config}
mkdir -p tests
mkdir -p docker/compose
mkdir -p docs
mkdir -p .github/workflows

# 2. نقل ملفات Python إلى src
echo "📝 تنظيم ملفات Python..."
mv app.py src/api/
mv api_server.py src/api/ 2>/dev/null || echo "✓ api_server.py (سيتم إنشاؤه)"
mv admin_app.py src/services/
mv apk_server.py src/services/
mv auth_app.py src/services/
mv analytics_app.py src/services/

# 3. نقل ملفات Docker
echo "🐳 تنظيم ملفات Docker..."
mv docker-compose.yml docker/compose/
mv Dockerfile docker/

# 4. نقل ملفات Monitoring
echo "📊 تنظيم ملفات Monitoring..."
mv monitoring/* docker/compose/ 2>/dev/null || true

# 5. نقل ملفات Nginx
echo "⚙️ تنظيم ملفات Nginx..."
mkdir -p docker/nginx
mv nginx.conf docker/nginx/

# 6. إنشاء .gitignore
echo "🔒 إنشاء .gitignore..."
cat > .gitignore << 'GITIGNORE'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Docker
.dockerignore
docker-compose.override.yml

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Environment
.env
.env.local
.env.*.local

# Logs
logs/
*.log
npm-debug.log*

# Database
*.db
*.sqlite
*.sqlite3

# Backups
backups/
*.backup

# Temp
tmp/
temp/
.tmp/

# OS
.DS_Store
Thumbs.db

# Certificates & Keys
certs/
*.pem
*.key
*.crt
GITIGNORE

# 7. إنشاء requirements.txt محسّن
echo "📦 فحص requirements.txt..."
if [ ! -f requirements.txt ]; then
  cat > requirements.txt << 'REQS'
Flask==3.0.0
flask-cors==4.0.0
psycopg2-binary==2.9.9
python-dotenv==1.0.0
requests==2.31.0
Werkzeug==3.0.0
click==8.1.7
REQS
fi

# 8. عرض البنية الجديدة
echo ""
echo "✅ البنية الجديدة:"
tree -L 2 -I '__pycache__|*.pyc' 2>/dev/null || find . -maxdepth 2 -type d | grep -v '\./\.' | sort

# 9. ملخص الملفات
echo ""
echo "📋 ملخص الملفات:"
echo "Python files: $(find src -name '*.py' | wc -l)"
echo "Config files: $(find . -maxdepth 1 -name '*.yml' -o -name '*.conf' -o -name '*.yaml' | wc -l)"
echo "Tests: $(find tests -name '*.py' 2>/dev/null | wc -l)"

