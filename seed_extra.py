"""Seed Extended CEFR Mock Tests: Reading 5-8, Listening 3-4, plus extra Writing & Speaking."""
from app import create_app
from extensions import db
from models import Test, Part, QuestionGroup, Question, WritingPrompt, SpeakingPrompt
from mock_tests_extra import (
    READING_MOCK_5_PARTS, READING_MOCK_6_PARTS, READING_MOCK_7_PARTS, READING_MOCK_8_PARTS,
    LISTENING_MOCK_3_PARTS, LISTENING_MOCK_4_PARTS,
    EXTRA_WRITING_PROMPTS, EXTRA_SPEAKING_PROMPTS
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


def seed_reading_test(title, parts_data):
    existing = Test.query.filter_by(title=title).first()
    if existing:
        print(f"  ⏭  Reading '{title}' already exists. Skipping.")
        return existing
    test = Test(title=title, skill="reading", duration_min=60, is_active=True)
    for number, part_title, passage, groups in parts_data:
        part = Part(number=number, title=part_title, passage=passage)
        for order, (qtype, instruction, questions) in enumerate(groups):
            group = QuestionGroup(order=order, qtype=qtype, instruction=instruction)
            for n, text, options, answer, level in questions:
                group.questions.append(Question(
                    number=n, text=text, options=options, answer=answer, cefr_level=level
                ))
            part.groups.append(group)
        test.parts.append(part)
    db.session.add(test)
    db.session.commit()
    q_count = sum(len(qs) for _, _, _, gs in parts_data for _, _, qs in gs)
    print(f"  ✅ Reading '{title}' added ({len(parts_data)} parts, {q_count} questions)")
    return test


def seed_listening_test(title, parts_data, audio_prefix):
    existing = Test.query.filter_by(title=title).first()
    if existing:
        print(f"  ⏭  Listening '{title}' already exists. Skipping.")
        return existing
    test = Test(title=title, skill="listening", duration_min=35, is_active=True)
    for number, part_title, transcript, groups in parts_data:
        audio_url = f"/static/audio/listening/{audio_prefix}_p{number}.mp3"
        part = Part(number=number, title=part_title, passage=transcript, audio_url=audio_url)
        for order, (qtype, instruction, questions) in enumerate(groups):
            group = QuestionGroup(order=order, qtype=qtype, instruction=instruction)
            for n, text, options, answer, level in questions:
                group.questions.append(Question(
                    number=n, text=text, options=options, answer=answer, cefr_level=level
                ))
            part.groups.append(group)
        test.parts.append(part)
    db.session.add(test)
    db.session.commit()
    q_count = sum(len(qs) for _, _, _, gs in parts_data for _, _, qs in gs)
    print(f"  ✅ Listening '{title}' added ({len(parts_data)} parts, {q_count} questions)")
    return test


def seed_dtm_listening_test(title, parts_data, audio_prefix):
    existing = Test.query.filter_by(title=title).first()
    if existing:
        print(f"  ⏭  DTM Listening '{title}' already exists. Skipping.")
        return existing
    test = Test(title=title, skill="listening", duration_min=35, is_active=True)
    for number, part_title, transcript, image_url, groups in parts_data:
        audio_url = f"/static/audio/listening/{audio_prefix}_p{number}.mp3"
        part = Part(number=number, title=part_title, passage=transcript,
                    audio_url=audio_url, image_url=image_url or None)
        for order, (qtype, instruction, questions) in enumerate(groups):
            group = QuestionGroup(order=order, qtype=qtype, instruction=instruction)
            for n, text, options, answer, level in questions:
                group.questions.append(Question(
                    number=n, text=text, options=options, answer=answer, cefr_level=level
                ))
            part.groups.append(group)
        test.parts.append(part)
    db.session.add(test)
    db.session.commit()
    q_count = sum(len(qs) for _, _, _, _, gs in parts_data for _, _, qs in gs)
    print(f"  ✅ DTM Listening '{title}' added ({len(parts_data)} parts, {q_count} questions)")
    return test


def seed_extra_writing():
    added = 0
    for task_type, title, lo, hi, mins, prompt in EXTRA_WRITING_PROMPTS:
        if not WritingPrompt.query.filter_by(title=title).first():
            db.session.add(WritingPrompt(
                task_type=task_type, title=title, prompt=prompt,
                min_words=lo, max_words=hi, minutes=mins
            ))
            added += 1
    db.session.commit()
    print(f"  ✅ Added {added} new Writing prompts")


def seed_extra_speaking():
    added = 0
    for part, title, think, speak, prompt in EXTRA_SPEAKING_PROMPTS:
        if not SpeakingPrompt.query.filter_by(title=title).first():
            db.session.add(SpeakingPrompt(
                part=part, title=title, think_seconds=think,
                speak_seconds=speak, prompt=prompt
            ))
            added += 1
    db.session.commit()
    print(f"  ✅ Added {added} new Speaking prompts")


def seed_all_extra():
    app = create_app()
    with app.app_context():
        print("\n🚀 Seeding Extended Mock Tests...")
        print("\n📖 Reading Mocks 5-10:")
        seed_reading_test("CEFR Reading Mock Test 5 (Multilevel)", READING_MOCK_5_PARTS)
        seed_reading_test("CEFR Reading Mock Test 6 (Multilevel)", READING_MOCK_6_PARTS)
        seed_reading_test("CEFR Reading Mock Test 7 (Multilevel)", READING_MOCK_7_PARTS)
        seed_reading_test("CEFR Reading Mock Test 8 (Multilevel)", READING_MOCK_8_PARTS)
        seed_reading_test("CEFR Reading Mock Test 9 (Multilevel)", READING_MOCK_9_PARTS)
        seed_reading_test("CEFR Reading Mock Test 10 (Multilevel)", READING_MOCK_10_PARTS)

        print("\n🎧 Listening Mocks 3-8:")
        seed_listening_test("CEFR Listening Mock Test 3 (Multilevel)", LISTENING_MOCK_3_PARTS, "test3")
        seed_listening_test("CEFR Listening Mock Test 4 (Multilevel)", LISTENING_MOCK_4_PARTS, "test4")
        seed_listening_test("CEFR Listening Mock Test 5 (Multilevel)", LISTENING_MOCK_5_PARTS, "test5")
        seed_listening_test("CEFR Listening Mock Test 6 (Multilevel)", LISTENING_MOCK_6_PARTS, "test6")
        seed_listening_test("CEFR Listening Mock Test 7 (Multilevel)", LISTENING_MOCK_7_PARTS, "test7")
        seed_listening_test("CEFR Listening Mock Test 8 (Multilevel)", LISTENING_MOCK_8_PARTS, "test8")

        print("\n🗺️  Official 6-Part DTM Listening Mocks (with Part 4 Map):")
        seed_dtm_listening_test("CEFR Listening DTM Mock 1 (6 Part + Xarita)", DTM_LISTENING_1_PARTS, "dtm1")
        seed_dtm_listening_test("CEFR Listening DTM Mock 2 (6 Part + Xarita)", DTM_LISTENING_2_PARTS, "dtm2")

        print("\n✍️  Extra Writing Prompts:")
        seed_extra_writing()

        print("\n🗣️  Extra Speaking Prompts:")
        seed_extra_speaking()

        # Print final counts
        print("\n" + "=" * 50)
        print("📊 FINAL DATABASE COUNTS:")
        print(f"   Tests total:      {Test.query.count()}")
        print(f"   Reading (active): {Test.query.filter_by(skill='reading', is_active=True).count()}")
        print(f"   Listening (active): {Test.query.filter_by(skill='listening', is_active=True).count()}")
        print(f"   Writing Prompts:  {WritingPrompt.query.count()}")
        print(f"   Speaking Prompts: {SpeakingPrompt.query.count()}")
        print("=" * 50)
        print("✅ All extended mock tests seeded successfully!\n")


if __name__ == "__main__":
    seed_all_extra()
