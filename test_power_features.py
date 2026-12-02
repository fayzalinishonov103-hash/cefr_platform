"""Tests for newly implemented power features:
1. Writing C1 Rewriter & In-Line Diff Coach
2. Speaking C1 Model Answers with HD British Audio
3. DTM CEFR Mock Simulator Scorecard & Diagnostic Insights
4. Diagnostic Weakness Heatmap & Targeted Drills
"""
import os
import pytest
from app import create_app
from extensions import db
from models import User, SkillResult, Attempt, Test as TestModel, Part, QuestionGroup, Question
from speaking_data import get_model_answer, MODEL_ANSWERS
import exam as exam_mod


@pytest.fixture()
def app(tmp_path):
    app = create_app({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{tmp_path/'power.db'}"
    })
    with app.app_context():
        db.create_all()
        u = User(name="Aziz", email="aziz@cefr.uz")
        u.set_password("pass123")
        db.session.add(u)
        db.session.commit()
    return app


def login(c, email="aziz@cefr.uz", password="pass123"):
    return c.post("/login", data={"email": email, "password": password})


def test_speaking_c1_model_answers_exist():
    # Verify model answers and audio for all prompts 1 to 30
    for pid in range(1, 31):
        ans = get_model_answer(pid)
        assert ans is not None
        assert "text" in ans and len(ans["text"]) > 50
        assert "collocations" in ans and len(ans["collocations"]) >= 3
        assert "audio_file" in ans
        assert os.path.exists(os.path.join("static", "audio", "examiner", f"model_{pid}.mp3"))


def test_listening_mock_audio_files_exist():
    for test_idx in (1, 2, 3, 4, 5, 6, 7, 8):
        for part_idx in range(1, 5):
            path = os.path.join("static", "audio", "listening", f"test{test_idx}_p{part_idx}.mp3")
            assert os.path.exists(path)
            assert os.path.getsize(path) > 10000
    for dtm_idx in range(1, 13):
        for part_idx in range(1, 7):
            path = os.path.join("static", "audio", "listening", f"dtm{dtm_idx}_p{part_idx}.mp3")
            assert os.path.exists(path)
            assert os.path.getsize(path) > 10000


def test_exam_insights_calculation():
    results = {
        "reading": {"score": 62.0},
        "listening": {"score": 65.0},
        "writing": {"score": 52.0},
        "speaking": {"score": 58.0}
    }
    insights = exam_mod.exam_insights(results, 59.3, "B2")
    assert len(insights) >= 2
    assert "Listening (65.0 ball)" in insights[0]
    assert "C1 darajaga erishish uchun" in insights[1]
    assert "Writing (52.0 ball)" in insights[1]


def test_writing_c1_rewrite_cached(app, monkeypatch):
    c = app.test_client()
    login(c)
    with app.app_context():
        u = User.query.filter_by(email="aziz@cefr.uz").first()
        res = SkillResult(
            user_id=u.id, skill="writing", scaled_score=55.0, cefr_level="B2",
            feedback={"score": 55.0, "text": "Technology helps education significantly in modern world.", "c1_rewrite": {"upgraded_full_text": "Technological advancements notably enhance contemporary pedagogy.", "sentences": []}}
        )
        db.session.add(res)
        db.session.commit()
        rid = res.id

    r = c.post(f"/writing/result/{rid}/rewrite-c1")
    assert r.status_code == 200
    res_data = r.get_json()
    assert res_data["ok"] is True
    assert "Technological advancements" in res_data["data"]["upgraded_full_text"]


def test_skills_drill_route(app):
    c = app.test_client()
    login(c)
    with app.app_context():
        u = User.query.filter_by(email="aziz@cefr.uz").first()
        t = TestModel(title="Reading Drill Test", skill="reading", is_active=True)
        db.session.add(t)
        db.session.commit()
        p = Part(test_id=t.id, number=1, passage="Passage for drill")
        db.session.add(p)
        db.session.commit()
        g = QuestionGroup(part_id=p.id, order=1, qtype="gap_fill", instruction="Fill gaps")
        db.session.add(g)
        db.session.commit()
        for i in range(1, 6):
            db.session.add(Question(group_id=g.id, number=i, text=f"Question {i} ___", answer="word", cefr_level="B2"))
        db.session.commit()

    r = c.get("/skills/drill/reading/gap_fill", follow_redirects=False)
    assert r.status_code == 302
    assert "/smart/" in r.headers["Location"]
