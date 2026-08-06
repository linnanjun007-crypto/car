import os
import sys

# 强制 Python 全局使用 UTF-8（防止 Windows 默认 GBK 导致的 UnicodeDecodeError）
os.environ.setdefault("PYTHONUTF8", "1")
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

from fastapi import FastAPI
from router import history_rt, ai_serarch_rt, user_rt


app = FastAPI()

app.include_router(user_rt.router)
app.include_router(history_rt.router)
app.include_router(ai_serarch_rt.router)

if __name__=='__main__':
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
    