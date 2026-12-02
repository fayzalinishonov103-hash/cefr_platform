"""Tests for engagement features: Exam Countdown Goal, Daily 2-Min Blitz (+XP), and Uzbek->C1 Collocation Arena."""
from datetime import date, timedelta
import pytest
from app import create_app
from extensions import db
from models import User, XpEvent


@pytest.fixture()
def client(tmp_path):
    app = create_app({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{tmp_path/'engage.db'}"
    })
    with app.app_context():
        db.create_all()
        u = User(name="Sardor", email="sardor@cefr.uz")
        u.set_password("StrongPass123!")
        db.session.add(u)
        db.session.commit()
    c = app.test_client()
    c.post("/login", data={"email": "sardor@cefr.uz", "password": "StrongPass123!"})
    return c


def test_exam_goal_and_countdown(client):
    target_day = (date.today() + timedelta(days=15)).isoformat()
    r = client.post("/dashboard/goal", data={"exam_date": target_day, "target_score": "65"}, follow_redirects=True)
    assert r.status_code == 200
    html = r.get_data(as_text=True)
    assert "15 kun qoldi" in html
    assert "65/75" in html


def test_daily_blitz_and_single_xp_award(client):
    r = client.get("/blitz")
    assert r.status_code == 200 and "KUNLIK 2 DAQIQALIK BLITZ" in r.get_data(as_text=True)

    import blitz
    _, qs = blitz._today_questions()
    answers = {str(q["idx"]): blitz.BLITZ_BANK[q["idx"]][2] for q in qs}
    r1 = client.post("/blitz/submit", json={"answers": answers})
    d1 = r1.get_json()
    assert r1.status_code == 200 and d1["ok"] is True and d1["correct"] == 5 and d1["xp"] == 35

    # Second submission same day should not double-pay XP
    r2 = client.post("/blitz/submit", json={"answers": answers})
    assert r2.get_json()["xp"] == 0


def test_collocations_arena_and_xp(client):
    r = client.get("/collocations")
    assert r.status_code == 200 and "of paramount importance" in r.get_data(as_text=True)
    r2 = client.post("/collocations/xp", json={"score": 7})
    assert r2.status_code == 200 and r2.get_json()["xp"] == 21
