# type: ignore
import os
import traceback
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from config import settings
from database import engine
from modules.authentification.auth import RedirectRequired
from views.login.login import router as login_router
from views.index.index import router as index_router
from views.sample.sample import router as sample_router
from views.sample.api import router as sample_api_router

IS_DEV = settings.is_dev

BASE_DIR = os.path.dirname(__file__)
STATIC_DIR = os.path.join(BASE_DIR, "static")
STATIC_DIST_DIR = os.path.join(STATIC_DIR, "distributions")


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    engine.dispose()


app = FastAPI(title="fastaq", lifespan=lifespan)
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# 開発時: static配下(favicon, distributions等)を直接マウント
# 本番時: ビルド済みdistを配信
mount_dir = STATIC_DIST_DIR if not IS_DEV and os.path.isdir(STATIC_DIST_DIR) else STATIC_DIR

if os.path.isdir(mount_dir):
    app.mount("/static", StaticFiles(directory=mount_dir), name="static")

app.include_router(index_router)
app.include_router(login_router)
app.include_router(sample_router)
app.include_router(sample_api_router)

@app.exception_handler(RedirectRequired)
async def redirect_required_handler(request: Request, exc: RedirectRequired):
    return RedirectResponse(url=exc.location, status_code=303)


def _wants_html(request: Request) -> bool:
    """ブラウザの直接アクセスかどうかをAcceptヘッダーで判定する。

    Axios等のJSON API呼び出しはこの分岐に入らず、従来通りJSONのエラーを返す。
    """
    return "text/html" in request.headers.get("accept", "")


def _render_error_page(request: Request, status_code: int, message: str):
    context = {
        "is_dev": IS_DEV,
        "page_title": f"Error {status_code}",
        "vite_dev_server": settings.vite_dev_server,
        "vite_entry": "pages/error/error.jsx",
        "file_name": "assets/error.js",
        "responses": {
            "status_code": status_code,
            "message": message,
        },
    }
    return templates.TemplateResponse(request, "index.html", context, status_code=status_code)


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    if _wants_html(request):
        return _render_error_page(request, exc.status_code, str(exc.detail))
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    traceback.print_exc()
    if _wants_html(request):
        return _render_error_page(request, 500, "Internal Server Error")
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})