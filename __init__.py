import os

# 自动加载同目录下的 .env 文件
env_path = os.path.join(os.path.dirname(__file__), ".env")
if os.path.exists(env_path):
    with open(env_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ[key.strip()] = value.strip()

from .prompt_optimizer import PromptOptimizer

NODE_CLASS_MAPPINGS = {"PromptOptimizer": PromptOptimizer}
NODE_DISPLAY_NAME_MAPPINGS = {"PromptOptimizer": "Simple API Prompt Optimizer"}

WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
