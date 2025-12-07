import sys
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.append(str(Path(__file__).parent.parent))

from remotejudge.app import app, db

with app.app_context():
    db.create_all()
    print("数据库已初始化")
