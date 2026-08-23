# -*- coding: utf-8 -*-
# type: ignore
import json
import re

from models.sample.DatSample import DatSample


def get_responses(html: str) -> dict:
    match = re.search(r"data-responses='([^']*)'", html)
    return json.loads(match.group(1))


def test_samples_page_redirects_when_not_logged_in(client):
    response = client.get("/samples", follow_redirects=False)

    assert response.status_code == 303
    assert response.headers["location"] == "/login"


def test_samples_page_lists_only_non_deleted_rows(logged_in_client, db):
    db.add(DatSample(content="visible"))
    db.commit()

    response = logged_in_client.get("/samples")

    responses = get_responses(response.text)
    assert [s["content"] for s in responses["samples"]] == ["visible"]


def test_store_requires_login(client):
    response = client.post("/samples/store", json={"content": "anonymous"})

    # CSRF Cookieすら無い完全な未訪問状態なのでCSRF検証で先に弾かれる
    assert response.status_code in (401, 403)


def test_store_requires_csrf_header(logged_in_client):
    response = logged_in_client.post("/samples/store", json={"content": "no csrf"})

    assert response.status_code == 403


def test_store_creates_sample(logged_in_client):
    csrf_token = logged_in_client.cookies.get("csrf_token")

    response = logged_in_client.post(
        "/samples/store",
        json={"content": "hello"},
        headers={"X-CSRF-Token": csrf_token},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["sample"]["content"] == "hello"


def test_update_changes_content(logged_in_client, db):
    sample = DatSample(content="before")
    db.add(sample)
    db.commit()
    db.refresh(sample)

    csrf_token = logged_in_client.cookies.get("csrf_token")
    response = logged_in_client.post(
        f"/samples/{sample.id}/update",
        json={"content": "after"},
        headers={"X-CSRF-Token": csrf_token},
    )

    assert response.status_code == 200
    assert response.json()["sample"]["content"] == "after"


def test_delete_is_soft_delete(logged_in_client, db):
    sample = DatSample(content="to be deleted")
    db.add(sample)
    db.commit()
    db.refresh(sample)
    sample_id = sample.id

    csrf_token = logged_in_client.cookies.get("csrf_token")
    response = logged_in_client.post(
        f"/samples/{sample_id}/delete",
        json={},
        headers={"X-CSRF-Token": csrf_token},
    )

    assert response.status_code == 200

    # 物理削除ではなくdeleted_atが立つだけ
    db.expire_all()
    still_exists = db.query(DatSample).filter(DatSample.id == sample_id).first()
    assert still_exists is not None
    assert still_exists.deleted_at is not None

    # 一覧には出てこない
    response = logged_in_client.get("/samples")
    responses = get_responses(response.text)
    assert responses["samples"] == []
