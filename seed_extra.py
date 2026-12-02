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
from mock_tests_speaking_pics import SPEAKING_PIC_PROMPTS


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
    for task_type, title, lo, hi, mins, prompt in EXTRA_WRITING_PROMPTS + MORE_WRITING_PROMPTS:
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
    for part, title, think, speak, prompt in EXTRA_SPEAKING_PROMPTS + MORE_SPEAKING_PROMPTS:
        if not SpeakingPrompt.query.filter_by(title=title).first():
            db.session.add(SpeakingPrompt(
                part=part, title=title, think_seconds=think,
                speak_seconds=speak, prompt=prompt
            ))
            added += 1
    for part, title, think, speak, img_url, prompt in SPEAKING_PIC_PROMPTS:
        existing = SpeakingPrompt.query.filter_by(title=title).first()
        if not existing:
            db.session.add(SpeakingPrompt(
                part=part, title=title, think_seconds=think,
                speak_seconds=speak, image_url=img_url, prompt=prompt
            ))
            added += 1
        elif not existing.image_url:
            existing.image_url = img_url
    db.session.commit()
    print(f"  ✅ Added {added} new Speaking prompts")


def seed_all_extra():
    app = create_app()
    with app.app_context():
        print("\n🚀 Seeding Extended Mock Tests...")
        print("\n📖 Reading Mocks 5-20:")
        for num, parts in [
            (5, READING_MOCK_5_PARTS), (6, READING_MOCK_6_PARTS),
            (7, READING_MOCK_7_PARTS), (8, READING_MOCK_8_PARTS),
            (9, READING_MOCK_9_PARTS), (10, READING_MOCK_10_PARTS),
            (11, READING_MOCK_11_PARTS), (12, READING_MOCK_12_PARTS),
            (13, READING_MOCK_13_PARTS), (14, READING_MOCK_14_PARTS),
            (15, READING_MOCK_15_PARTS), (16, READING_MOCK_16_PARTS),
            (17, READING_MOCK_17_PARTS), (18, READING_MOCK_18_PARTS),
            (19, READING_MOCK_19_PARTS), (20, READING_MOCK_20_PARTS),
        ]:
            seed_reading_test(f"CEFR Reading Mock Test {num} (Multilevel)", parts)

        print("\n🎧 Listening Mocks 3-8:")
        for num, parts in [
            (3, LISTENING_MOCK_3_PARTS), (4, LISTENING_MOCK_4_PARTS),
            (5, LISTENING_MOCK_5_PARTS), (6, LISTENING_MOCK_6_PARTS),
            (7, LISTENING_MOCK_7_PARTS), (8, LISTENING_MOCK_8_PARTS),
        ]:
            seed_listening_test(f"CEFR Listening Mock Test {num} (Multilevel)", parts, f"test{num}")

        print("\n🗺️  Official 6-Part DTM Listening Mocks 1-12 (with Part 4 Map):")
        for num, parts in [
            (1, DTM_LISTENING_1_PARTS), (2, DTM_LISTENING_2_PARTS),
            (3, DTM_LISTENING_3_PARTS), (4, DTM_LISTENING_4_PARTS),
            (5, DTM_LISTENING_5_PARTS), (6, DTM_LISTENING_6_PARTS),
            (7, DTM_LISTENING_7_PARTS), (8, DTM_LISTENING_8_PARTS),
            (9, DTM_LISTENING_9_PARTS), (10, DTM_LISTENING_10_PARTS),
            (11, DTM_LISTENING_11_PARTS), (12, DTM_LISTENING_12_PARTS),
        ]:
            seed_dtm_listening_test(f"CEFR Listening DTM Mock {num} (6 Part + Xarita)", parts, f"dtm{num}")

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
