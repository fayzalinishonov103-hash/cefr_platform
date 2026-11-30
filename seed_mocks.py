"""Insert CEFR Reading Mocks 3 & 4, Listening Mocks 1 & 2, and new Writing & Speaking Prompts into Database."""
from app import create_app
from extensions import db
from models import Test, Part, QuestionGroup, Question, WritingPrompt, SpeakingPrompt
from mock_tests_data import (
    READING_MOCK_3_PARTS, READING_MOCK_4_PARTS,
    LISTENING_MOCK_1_PARTS, LISTENING_MOCK_2_PARTS,
    NEW_WRITING_PROMPTS, NEW_SPEAKING_PROMPTS
)


def seed_reading_test(title, parts_data):
    existing = Test.query.filter_by(title=title).first()
    if existing:
        print(f"Reading test '{title}' already exists. Skipping.")
        return existing
    test = Test(title=title, skill="reading", duration_min=60, is_active=True)
    for number, part_title, passage, groups in parts_data:
        part = Part(number=number, title=part_title, passage=passage)
        for order, (qtype, instruction, questions) in enumerate(groups):
            group = QuestionGroup(order=order, qtype=qtype, instruction=instruction)
            for n, text, options, answer, level in questions:
                group.questions.append(Question(number=n, text=text, options=options, answer=answer, cefr_level=level))
            part.groups.append(group)
        test.parts.append(part)
    db.session.add(test)
    db.session.commit()
    print(f"Reading test '{title}' successfully added with {len(parts_data)} parts.")
    return test


def seed_listening_test(title, parts_data, audio_prefix):
    existing = Test.query.filter_by(title=title).first()
    if existing:
        print(f"Listening test '{title}' already exists. Skipping.")
        return existing
    test = Test(title=title, skill="listening", duration_min=35, is_active=True)
    for number, part_title, transcript, groups in parts_data:
        audio_url = f"/static/audio/listening/{audio_prefix}_p{number}.mp3"
        part = Part(number=number, title=part_title, passage=transcript, audio_url=audio_url)
        for order, (qtype, instruction, questions) in enumerate(groups):
            group = QuestionGroup(order=order, qtype=qtype, instruction=instruction)
            for n, text, options, answer, level in questions:
                group.questions.append(Question(number=n, text=text, options=options, answer=answer, cefr_level=level))
            part.groups.append(group)
        test.parts.append(part)
    db.session.add(test)
    db.session.commit()
    print(f"Listening test '{title}' successfully added with {len(parts_data)} parts and audio.")
    return test


def seed_writing_prompts():
    added = 0
    for task_type, title, lo, hi, mins, prompt in NEW_WRITING_PROMPTS:
        if not WritingPrompt.query.filter_by(title=title).first():
            db.session.add(WritingPrompt(
                task_type=task_type, title=title, prompt=prompt,
                min_words=lo, max_words=hi, minutes=mins
            ))
            added += 1
    db.session.commit()
    print(f"Added {added} new Writing prompts.")


def seed_speaking_prompts():
    added = 0
    for part, title, think, speak, prompt in NEW_SPEAKING_PROMPTS:
        if not SpeakingPrompt.query.filter_by(title=title).first():
            db.session.add(SpeakingPrompt(
                part=part, title=title, think_seconds=think,
                speak_seconds=speak, prompt=prompt
            ))
            added += 1
    db.session.commit()
    print(f"Added {added} new Speaking prompts.")


def seed_all_mocks():
    app = create_app()
    with app.app_context():
        print("Starting comprehensive Mock Test Seeding...")
        seed_reading_test("CEFR Reading Mock Test 3 (Multilevel)", READING_MOCK_3_PARTS)
        seed_reading_test("CEFR Reading Mock Test 4 (Multilevel)", READING_MOCK_4_PARTS)
        seed_listening_test("CEFR Listening Mock Test 1 (Multilevel)", LISTENING_MOCK_1_PARTS, "test1")
        seed_listening_test("CEFR Listening Mock Test 2 (Multilevel)", LISTENING_MOCK_2_PARTS, "test2")
        seed_writing_prompts()
        seed_speaking_prompts()
        print("All mock tests and prompts have been seeded into the database!")


if __name__ == "__main__":
    seed_all_mocks()
