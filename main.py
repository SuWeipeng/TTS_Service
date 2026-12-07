"""
TTS Service 应用入口

启动 TTS 服务。
"""

import sys
import os

project_root = os.path.dirname(os.path.abspath(__file__))

# 添加项目根目录到 Python 路径
sys.path.insert(0, project_root)

# HuggingFace 缓存与 nltk 数据固定在工程目录内；huggingface_hub / nltk 在导入时读取这两个变量，
# 所以必须先于 api.app（间接导入 melo、transformers）设置。setdefault 允许外部环境变量覆盖。
os.environ.setdefault("HF_HOME", os.path.join(project_root, "models", "hf_home"))
os.environ.setdefault("NLTK_DATA", os.path.join(project_root, "models", "nltk_data"))

from api.app import create_app
from config.settings import settings
import uvicorn

app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level.lower()
    )
