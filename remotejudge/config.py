import os

# 基础配置
SECRET_KEY = os.urandom(24)

# 数据库配置
basedir = os.path.abspath(os.path.dirname(__file__))
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'data.sqlite')
SQLALCHEMY_TRACK_MODIFICATIONS = False

# 评测配置
MAX_CODE_LENGTH = 65536  # 最大代码长度
TIME_LIMIT = 5  # 默认时间限制(秒)
MEMORY_LIMIT = 256  # 默认内存限制(MB)
