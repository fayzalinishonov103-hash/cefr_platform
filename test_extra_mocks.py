"""Comprehensive integrity tests for all CEFR Multilevel Mock Tests (Reading 3-8, Listening 1-4, Writing 20, Speaking 20)."""
import os
import pytest
from app import create_app
from extensions import db
from models import User, Test, Part, QuestionGroup, Question, WritingPrompt, SpeakingPrompt
from mock_tests_data import (
    READING_MOCK_3_PARTS, READING_MOCK_4_PARTS,
    LISTENING_MOCK_1_PARTS, LISTENING_MOCK_2_PARTS,
    NEW_WRITING_PROMPTS, NEW_SPEAKING_PROMPTS
)
from mock_tests_extra import (
    READING_MOCK_5_PARTS, READING_MOCK_6_PARTS, READING_MOCK_7_PARTS, READING_MOCK_8_PARTS,
    LISTENING_MOCK_3_PARTS, LISTENING_MOCK_4_PARTS,
    EXTRA_WRITING_PROMPTS, EXTRA_SPEAKING_PROMPTS, EXTRA_SPEAKING_C1_MODELS
)
from mock_tests_listening_56 import (
    LISTENING_MOCK_5_PARTS, LISTENING_MOCK_6_PARTS
)
from mock_tests_reading_9_10 import (
    READING_MOCK_9_PARTS, READING_MOCK_10_PARTS
)
from mock_tests_listening_7_8 import (
    LISTENING_MOCK_7_PARTS, LISTENING_MOCK_8_PARTS
)
from mock_tests_dtm_listening import (
    DTM_LISTENING_1_PARTS, DTM_LISTENING_2_PARTS
)
from mock_tests_reading_11_15 import (
    READING_MOCK_11_PARTS, READING_MOCK_12_PARTS, READING_MOCK_13_PARTS,
    READING_MOCK_14_PARTS, READING_MOCK_15_PARTS
)
from mock_tests_reading_16_20 import (
    READING_MOCK_16_PARTS, READING_MOCK_17_PARTS, READING_MOCK_18_PARTS,
    READING_MOCK_19_PARTS, READING_MOCK_20_PARTS
)
from mock_tests_dtm_listening_3_7 import (
    DTM_LISTENING_3_PARTS, DTM_LISTENING_4_PARTS, DTM_LISTENING_5_PARTS,
    DTM_LISTENING_6_PARTS, DTM_LISTENING_7_PARTS
)
from mock_tests_dtm_listening_8_12 import (
    DTM_LISTENING_8_PARTS, DTM_LISTENING_9_PARTS, DTM_LISTENING_10_PARTS,
    DTM_LISTENING_11_PARTS, DTM_LISTENING_12_PARTS
)
from mock_tests_ws_extra import (
    MORE_WRITING_PROMPTS, MORE_SPEAKING_PROMPTS
)
from speaking_data import get_model_answer


VALID_QTYPES = {"gap_fill", "match", "heading", "mcq", "tfng", "map"}
VALID_LEVELS = {"A2", "B1", "B2", "C1", "C2"}


@pytest.mark.parametrize("name,parts", [
    ("Reading 3", READING_MOCK_3_PARTS),
    ("Reading 4", READING_MOCK_4_PARTS),
    ("Reading 5", READING_MOCK_5_PARTS),
    ("Reading 6", READING_MOCK_6_PARTS),
    ("Reading 7", READING_MOCK_7_PARTS),
    ("Reading 8", READING_MOCK_8_PARTS),
    ("Reading 9", READING_MOCK_9_PARTS),
    ("Reading 10", READING_MOCK_10_PARTS),
    ("Reading 11", READING_MOCK_11_PARTS),
    ("Reading 12", READING_MOCK_12_PARTS),
    ("Reading 13", READING_MOCK_13_PARTS),
    ("Reading 14", READING_MOCK_14_PARTS),
    ("Reading 15", READING_MOCK_15_PARTS),
    ("Reading 16", READING_MOCK_16_PARTS),
    ("Reading 17", READING_MOCK_17_PARTS),
    ("Reading 18", READING_MOCK_18_PARTS),
    ("Reading 19", READING_MOCK_19_PARTS),
    ("Reading 20", READING_MOCK_20_PARTS),
])
def test_reading_mock_structure_35_questions(name, parts):
    assert len(parts) == 5, f"{name} must have 5 parts"
    q_numbers = []
    for part_num, title, passage, groups in parts:
        assert isinstance(part_num, int) and 1 <= part_num <= 5
        assert len(passage.strip()) > 100, f"{name} Part {part_num} passage too short"
        for qtype, instr, questions in groups:
            assert qtype in VALID_QTYPES, f"{name} invalid qtype: {qtype}"
            assert instr.strip(), f"{name} empty instruction"
            for q_num, text, options, answer, level in questions:
                assert level in VALID_LEVELS, f"{name} Q{q_num} invalid level: {level}"
                assert str(answer).strip(), f"{name} Q{q_num} empty answer"
                assert text.strip(), f"{name} Q{q_num} empty text"
                if qtype in ("mcq", "match", "heading", "tfng"):
                    assert isinstance(options, list) and len(options) >= 3, f"{name} Q{q_num} missing options"
                q_numbers.append(q_num)
    assert len(q_numbers) == 35, f"{name} expected 35 questions, got {len(q_numbers)}"
    assert sorted(q_numbers) == list(range(1, 36)), f"{name} question numbers not 1..35"


@pytest.mark.parametrize("name,parts", [
    ("Listening 1", LISTENING_MOCK_1_PARTS),
    ("Listening 2", LISTENING_MOCK_2_PARTS),
    ("Listening 3", LISTENING_MOCK_3_PARTS),
    ("Listening 4", LISTENING_MOCK_4_PARTS),
    ("Listening 5", LISTENING_MOCK_5_PARTS),
    ("Listening 6", LISTENING_MOCK_6_PARTS),
    ("Listening 7", LISTENING_MOCK_7_PARTS),
    ("Listening 8", LISTENING_MOCK_8_PARTS),
])
def test_listening_mock_structure_35_questions(name, parts):
    assert len(parts) == 4, f"{name} must have 4 parts"
    q_numbers = []
    for part_num, title, transcript, groups in parts:
        assert isinstance(part_num, int) and 1 <= part_num <= 4
        assert len(transcript.strip()) > 150, f"{name} Part {part_num} transcript too short"
        for qtype, instr, questions in groups:
            assert qtype in VALID_QTYPES, f"{name} invalid qtype: {qtype}"
            for q_num, text, options, answer, level in questions:
                assert level in VALID_LEVELS, f"{name} Q{q_num} invalid level: {level}"
                assert str(answer).strip(), f"{name} Q{q_num} empty answer"
                q_numbers.append(q_num)
    assert len(q_numbers) == 35, f"{name} expected 35 questions, got {len(q_numbers)}"
    assert sorted(q_numbers) == list(range(1, 36)), f"{name} question numbers not 1..35"


def test_extra_writing_and_speaking_prompts_valid():
    assert len(NEW_WRITING_PROMPTS) == 7
    assert len(EXTRA_WRITING_PROMPTS) == 8
    for task_type, title, lo, hi, mins, prompt in NEW_WRITING_PROMPTS + EXTRA_WRITING_PROMPTS:
        assert task_type in ("formal_letter", "informal_letter", "essay")
        assert lo < hi and mins >= 10
        assert len(prompt.strip()) > 40

    assert len(NEW_SPEAKING_PROMPTS) == 6
    assert len(EXTRA_SPEAKING_PROMPTS) == 8
    for part, title, think, speak, prompt in NEW_SPEAKING_PROMPTS + EXTRA_SPEAKING_PROMPTS:
        assert part in (1, 2, 3)
        assert think >= 10 and speak >= 30
        assert len(prompt.strip()) > 30


def test_all_30_speaking_c1_models_available():
    for pid in range(1, 31):
        ans = get_model_answer(pid)
        assert ans is not None, f"Speaking model {pid} missing"
        assert len(ans["text"]) > 100
        assert len(ans["collocations"]) >= 3
        assert ans["audio_file"] == f"/static/audio/examiner/model_{pid}.mp3"


def test_seed_all_idempotent(tmp_path):
    app = create_app({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{tmp_path/'full_seed.db'}"
    })
    with app.app_context():
        db.create_all()
        import seed
        import seed_mocks
        import seed_extra

        seed.seed()
        seed.seed_mock_test_2()
        seed.seed_extra_prompts()
        seed.seed_writing()
        seed.seed_speaking()

        for title, parts in [
            ("CEFR Reading Mock Test 3 (Multilevel)", READING_MOCK_3_PARTS),
            ("CEFR Reading Mock Test 4 (Multilevel)", READING_MOCK_4_PARTS),
        ]:
            seed_mocks.seed_reading_test(title, parts)
        for title, parts, prefix in [
            ("CEFR Listening Mock Test 1 (Multilevel)", LISTENING_MOCK_1_PARTS, "test1"),
            ("CEFR Listening Mock Test 2 (Multilevel)", LISTENING_MOCK_2_PARTS, "test2"),
        ]:
            seed_mocks.seed_listening_test(title, parts, prefix)
        seed_mocks.seed_writing_prompts()
        seed_mocks.seed_speaking_prompts()

        for title, parts in [
            ("CEFR Reading Mock Test 5 (Multilevel)", READING_MOCK_5_PARTS),
            ("CEFR Reading Mock Test 6 (Multilevel)", READING_MOCK_6_PARTS),
            ("CEFR Reading Mock Test 7 (Multilevel)", READING_MOCK_7_PARTS),
            ("CEFR Reading Mock Test 8 (Multilevel)", READING_MOCK_8_PARTS),
            ("CEFR Reading Mock Test 9 (Multilevel)", READING_MOCK_9_PARTS),
            ("CEFR Reading Mock Test 10 (Multilevel)", READING_MOCK_10_PARTS),
            ("CEFR Reading Mock Test 11 (Multilevel)", READING_MOCK_11_PARTS),
            ("CEFR Reading Mock Test 12 (Multilevel)", READING_MOCK_12_PARTS),
            ("CEFR Reading Mock Test 13 (Multilevel)", READING_MOCK_13_PARTS),
            ("CEFR Reading Mock Test 14 (Multilevel)", READING_MOCK_14_PARTS),
            ("CEFR Reading Mock Test 15 (Multilevel)", READING_MOCK_15_PARTS),
            ("CEFR Reading Mock Test 16 (Multilevel)", READING_MOCK_16_PARTS),
            ("CEFR Reading Mock Test 17 (Multilevel)", READING_MOCK_17_PARTS),
            ("CEFR Reading Mock Test 18 (Multilevel)", READING_MOCK_18_PARTS),
            ("CEFR Reading Mock Test 19 (Multilevel)", READING_MOCK_19_PARTS),
            ("CEFR Reading Mock Test 20 (Multilevel)", READING_MOCK_20_PARTS),
        ]:
            seed_extra.seed_reading_test(title, parts)
        for title, parts, prefix in [
            ("CEFR Listening Mock Test 3 (Multilevel)", LISTENING_MOCK_3_PARTS, "test3"),
            ("CEFR Listening Mock Test 4 (Multilevel)", LISTENING_MOCK_4_PARTS, "test4"),
            ("CEFR Listening Mock Test 5 (Multilevel)", LISTENING_MOCK_5_PARTS, "test5"),
            ("CEFR Listening Mock Test 6 (Multilevel)", LISTENING_MOCK_6_PARTS, "test6"),
            ("CEFR Listening Mock Test 7 (Multilevel)", LISTENING_MOCK_7_PARTS, "test7"),
            ("CEFR Listening Mock Test 8 (Multilevel)", LISTENING_MOCK_8_PARTS, "test8"),
        ]:
            seed_extra.seed_listening_test(title, parts, prefix)
        for title, parts, prefix in [
            ("CEFR Listening DTM Mock 1 (6 Part + Xarita)", DTM_LISTENING_1_PARTS, "dtm1"),
            ("CEFR Listening DTM Mock 2 (6 Part + Xarita)", DTM_LISTENING_2_PARTS, "dtm2"),
            ("CEFR Listening DTM Mock 3 (6 Part + Xarita)", DTM_LISTENING_3_PARTS, "dtm3"),
            ("CEFR Listening DTM Mock 4 (6 Part + Xarita)", DTM_LISTENING_4_PARTS, "dtm4"),
            ("CEFR Listening DTM Mock 5 (6 Part + Xarita)", DTM_LISTENING_5_PARTS, "dtm5"),
            ("CEFR Listening DTM Mock 6 (6 Part + Xarita)", DTM_LISTENING_6_PARTS, "dtm6"),
            ("CEFR Listening DTM Mock 7 (6 Part + Xarita)", DTM_LISTENING_7_PARTS, "dtm7"),
            ("CEFR Listening DTM Mock 8 (6 Part + Xarita)", DTM_LISTENING_8_PARTS, "dtm8"),
            ("CEFR Listening DTM Mock 9 (6 Part + Xarita)", DTM_LISTENING_9_PARTS, "dtm9"),
            ("CEFR Listening DTM Mock 10 (6 Part + Xarita)", DTM_LISTENING_10_PARTS, "dtm10"),
            ("CEFR Listening DTM Mock 11 (6 Part + Xarita)", DTM_LISTENING_11_PARTS, "dtm11"),
            ("CEFR Listening DTM Mock 12 (6 Part + Xarita)", DTM_LISTENING_12_PARTS, "dtm12"),
        ]:
            seed_extra.seed_dtm_listening_test(title, parts, prefix)
        seed_extra.seed_extra_writing()
        seed_extra.seed_extra_speaking()

        assert Test.query.filter_by(skill="reading", is_active=True).count() == 20
        assert Test.query.filter_by(skill="listening", is_active=True).count() == 20
        assert WritingPrompt.query.count() == 30
        assert SpeakingPrompt.query.count() == 36
        assert Question.query.count() == 40 * 35  # 20 reading + 20 listening = 1400 questions


@pytest.mark.parametrize("name,parts,expected_map", [
    ("DTM Listening 1", DTM_LISTENING_1_PARTS, "static/maps/dtm_map_1.png"),
    ("DTM Listening 2", DTM_LISTENING_2_PARTS, "static/maps/dtm_map_2.png"),
    ("DTM Listening 3", DTM_LISTENING_3_PARTS, "static/maps/dtm_map_3.png"),
    ("DTM Listening 4", DTM_LISTENING_4_PARTS, "static/maps/dtm_map_4.png"),
    ("DTM Listening 5", DTM_LISTENING_5_PARTS, "static/maps/dtm_map_5.png"),
    ("DTM Listening 6", DTM_LISTENING_6_PARTS, "static/maps/dtm_map_6.png"),
    ("DTM Listening 7", DTM_LISTENING_7_PARTS, "static/maps/dtm_map_7.png"),
    ("DTM Listening 8", DTM_LISTENING_8_PARTS, "static/maps/dtm_map_8.png"),
    ("DTM Listening 9", DTM_LISTENING_9_PARTS, "static/maps/dtm_map_9.png"),
    ("DTM Listening 10", DTM_LISTENING_10_PARTS, "static/maps/dtm_map_10.png"),
    ("DTM Listening 11", DTM_LISTENING_11_PARTS, "static/maps/dtm_map_11.png"),
    ("DTM Listening 12", DTM_LISTENING_12_PARTS, "static/maps/dtm_map_12.png"),
])
def test_dtm_listening_6_parts_and_map(name, parts, expected_map):
    assert len(parts) == 6
    assert os.path.exists(expected_map)
    q_numbers = []
    has_map = False
    for pnum, title, script, img_url, groups in parts:
        assert len(script.strip()) > 200
        if pnum == 4:
            assert img_url and img_url.endswith(os.path.basename(expected_map))
        for qtype, instr, qs in groups:
            assert qtype in VALID_QTYPES
            if qtype == "map":
                has_map = True
            for qn, txt, opts, ans, lvl in qs:
                assert lvl in VALID_LEVELS
                assert str(ans).strip()
                if qtype == "gap_fill":
                    assert "___" in txt and "____" not in txt
                q_numbers.append(qn)
    assert has_map is True
    assert sorted(q_numbers) == list(range(1, 36))


def test_all_primary_routes_render_cleanly(tmp_path):
    app = create_app({
        "TESTING": True,
        "WTF_CSRF_ENABLED": False,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{tmp_path/'routes.db'}"
    })
    with app.app_context():
        db.create_all()
        u = User(name="Tester", email="tester@cefr.uz")
        u.set_password("TestPass123!")
        db.session.add(u)
        db.session.commit()

    c = app.test_client()
    # Public routes
    for url in ["/", "/login", "/register", "/health", "/maxfiylik", "/shartlar"]:
        r = c.get(url)
        assert r.status_code == 200, f"GET {url} failed with {r.status_code}"

    # Authenticated routes
    c.post("/login", data={"email": "tester@cefr.uz", "password": "TestPass123!"})
    for url in [
        "/dashboard", "/reading", "/listening", "/writing", "/speaking",
        "/exam", "/profile", "/vocab", "/shadowing", "/listening/dictation",
        "/smart", "/leaderboard", "/mistakes", "/settings"
    ]:
        r = c.get(url)
        assert r.status_code == 200, f"Authenticated GET {url} failed with {r.status_code}"
