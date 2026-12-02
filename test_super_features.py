"""Tests for the 4 super features:
1. Reading & Listening AI Explanation ('AI tushuntirsin')
2. Speaking Part 1.2 Picture Description & Comparison (6 PNGs, 6 prompts, 6 C1 audios)
3. Full 60-min DTM Writing Exam (Task 1 + Task 2 with 1/3 + 2/3 weighted scoring)
4. Viral Share Card JS asset
"""
import os
import pytest
import ai_provider
from app import create_app
from extensions import db
from models import User, Test, Part, QuestionGroup, Question, Attempt, WritingPrompt, SpeakingPrompt, SkillResult
from speaking_data import get_model_answer


@pytest.fixture()
def app(tmp_path):
    app = create_app({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{tmp_path/'super.db'}"
    })
    with app.app_context():
        db.create_all()
        u = User(name="Dilnoza", email="dilnoza@cefr.uz")
        u.set_password("StrongPass123!")
        db.session.add(u)
        db.session.commit()
    return app


def login(c):
    return c.post("/login", data={"email": "dilnoza@cefr.uz", "password": "StrongPass123!"})


def test_share_card_js_exists():
    assert os.path.exists(os.path.join("static", "share_card.js"))


def test_speaking_part12_pictures_and_models():
    for i in range(1, 7):
        assert os.path.exists(os.path.join("static", "maps", f"spk_pic_{i}.png"))
    for pid in range(31, 37):
        ans = get_model_answer(pid)
        assert ans is not None and len(ans["text"]) > 100
        assert os.path.exists(os.path.join("static", "audio", "examiner", f"model_{pid}.mp3"))


def test_reading_explain_endpoint(app, monkeypatch):
    monkeypatch.setattr(ai_provider, "chat_completion", lambda *a, **k: "1-paragrafda quyosh haqida aytilgani uchun javob B.")
    c = app.test_client()
    login(c)
    with app.app_context():
        u = User.query.filter_by(email="dilnoza@cefr.uz").first()
        t = Test(title="Explain Reading", skill="reading", is_active=True)
        p = Part(number=1, title="P1", passage="The sun rises in the east.")
        g = QuestionGroup(order=0, qtype="mcq", instruction="Choose")
        g.questions.append(Question(number=1, text="Where does the sun rise?", options=[["a", "West"], ["b", "East"], ["c", "North"]], answer="b", cefr_level="A2"))
        p.groups.append(g)
        t.parts.append(p)
        db.session.add(t)
        db.session.flush()
        from datetime import datetime, timezone
        at = Attempt(user_id=u.id, test_id=t.id, finished_at=datetime.now(timezone.utc), answers={"1": "a"}, raw_score=0, max_score=1, scaled_score=0.0, cefr_level="A1")
        db.session.add(at)
        db.session.commit()
        aid = at.id

    r = c.post(f"/attempt/{aid}/explain", json={"question": 1})
    assert r.status_code == 200
    d = r.get_json()
    assert d["ok"] is True and "1-paragraf" in d["explanation"]


def test_writing_full_exam_weighted_score(app, monkeypatch):
    import writing
    # First call (Task 1) -> B1 (50 pts), Second call (Task 2) -> C1 (68 pts)
    replies = iter([
        '{"on_topic": true, "criteria": {"task_achievement": {"level": "B1", "comment": "ok"}, "coherence": {"level": "B1", "comment": "ok"}, "vocabulary": {"level": "B1", "comment": "ok"}, "grammar": {"level": "B1", "comment": "ok"}}, "strengths": ["Clear"], "errors": [], "next_steps": ["More vocab"]}',
        '{"on_topic": true, "criteria": {"task_achievement": {"level": "C1", "comment": "great"}, "coherence": {"level": "C1", "comment": "great"}, "vocabulary": {"level": "C1", "comment": "great"}, "grammar": {"level": "C1", "comment": "great"}}, "strengths": ["Strong"], "errors": [], "next_steps": ["Keep going"]}',
    ])
    monkeypatch.setattr(writing, "ask_grader", lambda s, u: next(replies))

    c = app.test_client()
    login(c)
    with app.app_context():
        p1 = WritingPrompt(task_type="formal_letter", title="Letter 1", prompt="Write a letter", min_words=20, max_words=150, minutes=20)
        p2 = WritingPrompt(task_type="essay", title="Essay 1", prompt="Write an essay", min_words=30, max_words=250, minutes=40)
        db.session.add_all([p1, p2])
        db.session.commit()
        p1_id, p2_id = p1.id, p2.id

    assert c.get("/writing/full-exam").status_code == 200
    r = c.post("/writing/full-exam/submit", data={
        "p1_id": p1_id,
        "p2_id": p2_id,
        "text1": " ".join(["word"] * 30),
        "text2": " ".join(["essay"] * 45),
    }, follow_redirects=False)
    assert r.status_code == 302
    with app.app_context():
        res = SkillResult.query.order_by(SkillResult.id.desc()).first()
        assert res is not None and res.skill == "writing"
        # B1 = 44, C1 = 70 -> 44*(1/3) + 70*(2/3) = 61.3 (B2)
        assert res.scaled_score == 61.3 and res.cefr_level == "B2"
