# type: ignore
import json
import os
import traceback

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

APP_ENV = os.getenv("APP_ENV", "local")
IS_DEV = APP_ENV in ("local", "develop")

BASE_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(BASE_DIR, "static")
STATIC_DIST_DIR = os.path.join(STATIC_DIR, "distributions")
MANIFEST_PATH = os.path.join(STATIC_DIST_DIR, ".vite", "manifest.json")

app = FastAPI(title="fastaq")
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# 開発時: static配下(favicon, distributions等)を直接マウント
# 本番時: ビルド済みdistを配信
mount_dir = STATIC_DIST_DIR if not IS_DEV and os.path.isdir(STATIC_DIST_DIR) else STATIC_DIR

if os.path.isdir(mount_dir):
    app.mount("/static", StaticFiles(directory=mount_dir), name="static")


def get_vite_asset(entry: str) -> dict:
    """本番ビルド後のmanifest.jsonから、対象entryのファイルパスを引く。

    開発時はViteのdevサーバーを直接読み込むので使わない。
    manifest.json内のパスは static/dist/ からの相対パスになっている想定。
    """
    if not os.path.exists(MANIFEST_PATH):
        return {"file": None, "css": []}

    with open(MANIFEST_PATH, encoding="utf-8") as f:
        manifest = json.load(f)

    chunk = manifest.get(entry, {})
    return {
        "file": chunk.get("file"),
        "css": chunk.get("css", []),
    }


@app.get("/healthz", include_in_schema=False)
async def healthz():
    return {"status": "ok"}


# View層(Jinja2、Swagger対象外)とAPI層(Swagger対象)は別々のrouterファイルに
# 分割していく想定。ここではまず動作確認用の最小エンドポイントだけ用意する。
@app.get("/", include_in_schema=False)
async def index(request: Request):
    try:
        data = {"message": "fastaq is running"}
        context = {
            "page_title": "Home",
            "is_dev": IS_DEV,
            "data": data,
            "vite_dev_server": "http://localhost:5173",
            "vite_entry": "pages/index/index.jsx",
        }
    
        if not IS_DEV:
            asset = get_vite_asset("src/index.jsx")
            context["file_name"] = asset["file"]
            context["asset_css"] = asset["css"]
    
        return templates.TemplateResponse(request, "index.html", context)
    except Exception as e:
        return {
            "status": "NG",
            "error": str(e),
            "traceback": traceback.format_exc(),
        }