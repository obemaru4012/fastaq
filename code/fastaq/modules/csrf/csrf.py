# -*- coding: utf-8 -*-
# type: ignore
import secrets

from fastapi import HTTPException, Request, Response, status
from fastapi.templating import Jinja2Templates

CSRF_COOKIE_NAME = "csrf_token"
CSRF_TOKEN_MAX_AGE = 60 * 30  # 30分。これを過ぎるとブラウザがCookieを自動破棄し、フォームが失効する


def generate_csrf_token() -> str:
    """フォームに埋め込む用のCSRFトークンを生成する。"""
    return secrets.token_urlsafe(32)


def set_csrf_cookie(response: Response, token: str, max_age: int = CSRF_TOKEN_MAX_AGE) -> None:
    """生成したトークンをCookieにセットする(double submit cookie方式の「送り側」)。"""
    response.set_cookie(
        CSRF_COOKIE_NAME,
        token,
        httponly=True,
        samesite="lax",
        max_age=max_age,
    )


def verify_csrf_token(request: Request, submitted_token: str) -> None:
    """CookieのトークンとPOSTで送られてきたトークンを突き合わせる。不一致なら403。"""
    cookie_token = request.cookies.get(CSRF_COOKIE_NAME)
    if not cookie_token or not submitted_token or not secrets.compare_digest(cookie_token, submitted_token):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "CSRF token mismatch")


def render_with_csrf(
    templates: Jinja2Templates,
    request: Request,
    name: str,
    context: dict,
    status_code: int = 200,
) -> Response:
    """CSRFトークンの生成・context埋め込み・Cookieセットまでを1回でまとめる。

    Cookieとフォームに同じトークンを埋め込む必要があるため、
    generate_csrf_token()を都度個別に呼ぶと値がズレて必ず不一致になる。
    このヘルパーを経由することでその不整合を防ぐ。
    """
    csrf_token = generate_csrf_token()
    responses = {**context.get("responses", {}), "csrf_token": csrf_token}
    response = templates.TemplateResponse(
        request, name, {**context, "responses": responses}, status_code=status_code
    )
    set_csrf_cookie(response, csrf_token)
    return response


SAFE_METHODS = ("GET", "HEAD", "OPTIONS")


async def verify_csrf(request: Request) -> None:
    """routerのdependenciesに登録するだけで、POST等の度に自動でCSRF検証を行う。

    GET/HEAD/OPTIONSは状態を変更しないため対象外(=検証をスキップ)。
    ネイティブform送信(login等)は`csrf_token`フォームフィールド、
    Axios経由のJSON API呼び出しは`X-CSRF-Token`ヘッダーで送られてくる想定。
    ヘッダーがあればそちらを優先し、無い場合だけform bodyをパースする
    (JSONボディに対してrequest.form()を呼ばないようにするため)。
    """
    if request.method in SAFE_METHODS:
        return

    submitted_token = request.headers.get("x-csrf-token")
    if submitted_token is None:
        form = await request.form()
        submitted_token = form.get("csrf_token", "")

    verify_csrf_token(request, submitted_token)
