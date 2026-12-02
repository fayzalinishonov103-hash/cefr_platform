"""Daily 2-Minute CEFR Blitz Challenge (/blitz) & Uzbek-to-C1 Collocation Arena (/collocations)."""
import random
from datetime import date
from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
import gamify
from models import XpEvent

bp = Blueprint("blitz", __name__)

BLITZ_BANK = [
    ("Which C1 phrase best replaces 'very important' in an academic essay?", ["of paramount importance", "very big deal", "super helpful", "nice to have"], 0, "Academic essays prefer 'of paramount importance' or 'pivotal'."),
    ("Choose the correct preposition: 'The committee is committed ___ reducing carbon emissions.'", ["for", "to", "with", "at"], 1, "'Committed to + V-ing' (preposition 'to', not infinitive)."),
    ("Identify the correct inversion: '___ had the lecture begun than the power went out.'", ["No sooner", "Hardly", "Scarcely", "Not only"], 0, "'No sooner ... than' is the exact correlative pair."),
    ("Which word means 'to make a bad situation less severe'?", ["exacerbate", "mitigate", "proliferate", "disseminate"], 1, "'Mitigate' = yumshatmoq / kamaytirmoq; 'exacerbate' = og'irlashtirmoq."),
    ("Pick the natural C1 collocation: 'Technology plays a ___ role in modern pedagogy.'", ["heavy", "pivotal", "strong", "tall"], 1, "'Play a pivotal/crucial role' is a classic C1 collocation."),
    ("Complete: 'Had I known about the deadline, I ___ earlier.'", ["would apply", "would have applied", "applied", "will apply"], 1, "3rd Conditional inversion: 'Had I known..., I would have + V3'."),
    ("Which verb collocates naturally with 'research'?", ["make", "do / conduct", "create", "build"], 1, "Always say 'conduct/do research', never 'make research'."),
    ("What does 'ubiquitous' mean?", ["extremely rare", "present everywhere", "financially costly", "morally wrong"], 1, "'Ubiquitous' = hamma joyda uchraydigan (C1)."),
    ("Choose the right connector: '___ the high cost, solar adoption is accelerating.'", ["Although", "Despite", "However", "Whereas"], 1, "'Despite' is followed by a noun phrase ('the high cost')."),
    ("Pick the C1 synonym for 'solve a problem':", ["tackle / address an issue", "break a problem", "finish a trouble", "cancel a problem"], 0, "'Address/tackle an issue' is standard C1 Writing/Speaking."),
    ("Which sentence is grammatically accurate?", ["Not only he passed, but also won.", "Not only did he pass, but he also won.", "Not only passed he, he won.", "Not only he did pass, but won."], 1, "Negative adverbial 'Not only' at the start requires inversion: 'did he pass'."),
    ("Choose the meaning of 'double-edged sword':", ["a completely useless tool", "something with both benefits and drawbacks", "a historical weapon only", "a sudden financial loss"], 1, "Ideal for balanced essays: 'bir vaqtda ham foydali, ham xavfli'."),
    ("Complete: 'Students should refrain ___ using mobile phones during the exam.'", ["of", "from", "against", "about"], 1, "'Refrain from + V-ing' = o'zini tiymoq."),
    ("Which word fits? 'The government must implement ___ measures to curb pollution.'", ["stringent", "softly", "fragile", "narrow"], 0, "'Stringent measures' = qat'iy choralar (C1)."),
    ("Choose the correct passive: 'The museum ___ in 1924.'", ["was founded", "founded", "was found", "has founded"], 0, "'Found' (asos solmoq) -> past passive 'was founded' (not 'found' = topmoq)."),
    ("Which phrase expresses concession?", ["Furthermore", "Notwithstanding this", "Consequently", "As a result"], 1, "'Notwithstanding this' = shunga qaramay (C1)."),
    ("Complete: 'Rarely ___ such a dramatic shift in consumer habits.'", ["we see", "have we seen", "we have seen", "seen we"], 1, "'Rarely' at the beginning triggers auxiliary inversion: 'have we seen'."),
    ("Pick the correct collocation: 'pose a serious ___ to biodiversity'", ["threat", "harm", "damage", "dangerously"], 0, "'Pose a threat to' = xavf tug'dirmoq."),
    ("What does 'detrimental' mean?", ["beneficial", "harmful / damaging", "temporary", "optional"], 1, "'Detrimental impact' = zararli ta'sir (C1)."),
    ("Complete: 'It is high time the council ___ the road markings.'", ["repaints", "repainted", "will repaint", "repainting"], 1, "'It is high time + Past Simple' expresses urgency."),
]

COLLOCATIONS = [
    {"uz": "Juda katta ahamiyatga ega", "basic": "very important", "c1": "of paramount importance", "ex": "Digital literacy is of paramount importance in modern education."},
    {"uz": "Hal qiluvchi rol o'ynaydi", "basic": "plays a big role", "c1": "plays a pivotal role", "ex": "Sleep plays a pivotal role in memory consolidation."},
    {"uz": "Muammoning ildizini hal qilmoq", "basic": "solve the problem", "c1": "address the underlying issue", "ex": "Policies must address the underlying causes of air pollution."},
    {"uz": "Zararli ta'sir ko'rsatmoq", "basic": "have a bad effect", "c1": "exert a detrimental impact", "ex": "Excessive screen time can exert a detrimental impact on focus."},
    {"uz": "Ikki qirrali qilich (ham foydali, ham zararli)", "basic": "good and bad thing", "c1": "a double-edged sword", "ex": "Artificial intelligence in classrooms is a double-edged sword."},
    {"uz": "Qat'iy choralar ko'rmoq", "basic": "make strict rules", "c1": "implement stringent measures", "ex": "Authorities must implement stringent measures against illegal logging."},
    {"uz": "Jiddiy xavf tug'dirmoq", "basic": "be dangerous for", "c1": "pose a grave threat to", "ex": "Microplastics pose a grave threat to marine ecosystems."},
    {"uz": "Oqilona muvozanatni saqlamoq", "basic": "keep a good balance", "c1": "strike a judicious balance", "ex": "Schools need to strike a judicious balance between theory and practice."},
    {"uz": "Tub burilish / o'zgarish", "basic": "a big change", "c1": "a paradigm shift", "ex": "Remote work has triggered a paradigm shift in corporate culture."},
    {"uz": "Muammoni yanada og'irlashtirmoq", "basic": "make worse", "c1": "exacerbate the situation", "ex": "Unplanned urbanization can exacerbate traffic congestion."},
    {"uz": "Salbiy oqibatlarni yumshatmoq", "basic": "make less bad", "c1": "mitigate the adverse effects", "ex": "Urban trees help mitigate the adverse effects of summer heat."},
    {"uz": "Keng tarqalgan / hamma joyda bor", "basic": "everywhere", "c1": "become ubiquitous", "ex": "Smartphones have become ubiquitous across every age group."},
    {"uz": "Chuqur taassurot qoldirmoq", "basic": "give a strong feeling", "c1": "leave an indelible impression", "ex": "Samarkand's Registan leaves an indelible impression on visitors."},
    {"uz": "Moliyaviy yukni yengillashtirmoq", "basic": "reduce money stress", "c1": "alleviate the financial burden", "ex": "Scholarships alleviate the financial burden on low-income students."},
    {"uz": "Beparvo qilib bo'lmaydigan darajada muhim", "basic": "cannot ignore", "c1": "indispensable component", "ex": "Critical thinking is an indispensable component of higher education."},
    {"uz": "Qisqa muddatli foyda uchun voz kechmoq", "basic": "lose good things for speed", "c1": "sacrifice long-term sustainability", "ex": "Fast fashion sacrifices long-term sustainability for cheap prices."},
    {"uz": "Fikrlar doirasini kengaytirmoq", "basic": "open the mind", "c1": "broaden one's horizons", "ex": "Studying abroad inevitably broadens a student's horizons."},
    {"uz": "O'zaro bog'liq va ajralmas", "basic": "connected together", "c1": "inextricably linked", "ex": "Economic growth and education quality are inextricably linked."},
    {"uz": "Samimiy aytganda / ochig'i", "basic": "to be honest", "c1": "to be completely candid", "ex": "To be completely candid, my first mock test was quite challenging."},
    {"uz": "Buni rad etib bo'lmaydi", "basic": "it is true", "c1": "it is an indisputable fact", "ex": "It is an indisputable fact that renewable energy costs are falling."},
]


def _today_questions():
    today_str = date.today().isoformat()
    rng = random.Random(today_str)
    idxs = rng.sample(range(len(BLITZ_BANK)), 5)
    return today_str, [{"idx": i, "q": BLITZ_BANK[i][0], "opts": BLITZ_BANK[i][1]} for i in idxs]


@bp.route("/blitz")
@login_required
def daily_blitz():
    today_str, questions = _today_questions()
    done_today = XpEvent.query.filter_by(user_id=current_user.id, reason="daily_blitz", ref=today_str).first() is not None
    return render_template("blitz.html", today=today_str, questions=questions, done_today=done_today)


@bp.route("/blitz/submit", methods=["POST"])
@login_required
def daily_blitz_submit():
    today_str, questions = _today_questions()
    data = request.get_json(silent=True) or {}
    answers = data.get("answers") or {}
    correct = 0
    details = []
    for item in questions:
        qid = str(item["idx"])
        chosen = answers.get(qid)
        ans_idx = BLITZ_BANK[item["idx"]][2]
        ok = (chosen == ans_idx)
        if ok:
            correct += 1
        details.append({
            "idx": item["idx"],
            "ok": ok,
            "correct_idx": ans_idx,
            "note": BLITZ_BANK[item["idx"]][3],
        })
    xp_gain = 10 + correct * 5
    paid = gamify.award(current_user.id, xp_gain, "daily_blitz", today_str)
    return jsonify(ok=True, correct=correct, total=len(questions), xp=(xp_gain if paid else 0), details=details)


@bp.route("/collocations")
@login_required
def collocations_arena():
    items = list(COLLOCATIONS)
    quiz = random.sample(COLLOCATIONS, min(8, len(COLLOCATIONS)))
    return render_template("collocations.html", items=items, quiz=quiz)


@bp.route("/collocations/xp", methods=["POST"])
@login_required
def collocations_xp():
    data = request.get_json(silent=True) or {}
    score = int(data.get("score") or 0)
    today_str = date.today().isoformat()
    paid = gamify.award(current_user.id, min(25, max(5, score * 3)), "collocation_arena", today_str)
    return jsonify(ok=True, xp=(min(25, max(5, score * 3)) if paid else 0))
