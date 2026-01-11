#!/bin/bash
BACKUP_DIR="/opt/mdm-platform/backups"
DATE=$(date +%Y-%m-%d_%H-%M-%S)
mkdir -p $BACKUP_DIR
PGPASSWORD=Aahlam-1983 pg_dump -h localhost -U ptsdirect_mdm ptsdirect_mdm > "$BACKUP_DIR/mdm_db_$DATE.sql" 2>/dev/null
gzip "$BACKUP_DIR/mdm_db_$DATE.sql"
find $BACKUP_DIR -name "mdm_db_*.sql.gz" -mtime +7 -delete
echo "Backup: $BACKUP_DIR/mdm_db_$DATE.sql.gz"
