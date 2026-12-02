"""Official DTM Speaking Part 1.2 (Picture Description & Comparison) prompts and C1 Band 8.5 models (IDs 31-36)."""

SPEAKING_PIC_PROMPTS = [
    (1, "Part 1.2 · Picture Comparison: Online vs Classroom Learning", 15, 45, "/static/maps/spk_pic_1.png",
     "Look at the two pictures and answer the questions:\n- Compare the two learning environments shown in Picture A and Picture B.\n- What are the main advantages and drawbacks of each method?\n- Which way of studying do you personally prefer, and why?"),
    (1, "Part 1.2 · Picture Comparison: City Flat vs Village Cottage", 15, 45, "/static/maps/spk_pic_2.png",
     "Look at the two pictures and answer the questions:\n- Describe what you see in both living environments.\n- Why might young professionals prefer Picture A while families prefer Picture B?\n- Where would you choose to live in the future?"),
    (1, "Part 1.2 · Picture Comparison: Public Bus vs Cycling", 15, 45, "/static/maps/spk_pic_3.png",
     "Look at the two pictures and answer the questions:\n- Compare these two ways of commuting in a modern city.\n- What challenges might commuters face in each situation?\n- How can cities encourage more people to use eco-friendly transport?"),
    (1, "Part 1.2 · Picture Comparison: Printed Books vs E-Readers", 15, 45, "/static/maps/spk_pic_4.png",
     "Look at the two pictures and answer the questions:\n- Compare reading physical books in a library with using a digital e-reader.\n- In what situations is an e-reader more practical than a printed book?\n- Do you think traditional libraries will still exist in twenty years?"),
    (1, "Part 1.2 · Picture Comparison: Solo Gym vs Team Sports", 15, 45, "/static/maps/spk_pic_5.png",
     "Look at the two pictures and answer the questions:\n- Contrast exercising alone at a gym with playing a team sport outdoors.\n- What different skills or benefits does each activity develop?\n- Which type of exercise helps you stay motivated longer?"),
    (1, "Part 1.2 · Picture Comparison: Fast Food vs Home-Cooked Meal", 15, 45, "/static/maps/spk_pic_6.png",
     "Look at the two pictures and answer the questions:\n- Compare the two dining situations shown in the pictures.\n- Why do busy people often rely on fast food despite its health risks?\n- How important are shared family meals in Uzbek culture?"),
]

SPEAKING_PIC_C1_MODELS = {
    31: {
        "text": "Both photographs illustrate contemporary approaches to education, yet they differ markedly in social dynamics and flexibility. Picture A depicts an independent learner engaging with an online video lecture on a laptop in a quiet room, which affords remarkable convenience and self-paced revision. Conversely, Picture B showcases a traditional classroom seminar led by an instructor, fostering spontaneous debate and collaborative problem-solving among peers. While online study suits busy schedules, I personally gravitate toward classroom learning because live interaction keeps me accountable and sharpens critical thinking.",
        "collocations": [
            {"phrase": "differ markedly in", "uz": "...jihatidan keskin farq qiladi"},
            {"phrase": "affords remarkable convenience", "uz": "katta qulaylik yaratadi"},
            {"phrase": "spontaneous debate", "uz": "jonli va erkin munozara"},
            {"phrase": "keeps me accountable", "uz": "meni masʼuliyatli boʻlishga undaydi"},
        ],
        "structure": "Contrastive linkers ('yet', 'Conversely', 'While') va Participle clauses."
    },
    32: {
        "text": "These two images present a striking contrast between metropolitan convenience and rural tranquility. In Picture A, a high-rise city apartment offers immediate proximity to workplaces, public transit, and vibrant cultural venues, though residents must contend with traffic noise and limited space. By contrast, Picture B portrays a serene countryside cottage surrounded by lush greenery, offering fresh air and privacy at the expense of longer commutes. Ideally, I would opt for a quiet suburban home that balances peaceful nature with reasonable city access.",
        "collocations": [
            {"phrase": "striking contrast between", "uz": "...oʻrtasidagi yaqqol tafovut"},
            {"phrase": "immediate proximity to", "uz": "...ga juda yaqin joylashuv"},
            {"phrase": "contend with traffic noise", "uz": "tirbandlik shovqiniga chidamoq"},
            {"phrase": "at the expense of", "uz": "...hisobiga / evaziga"},
        ],
        "structure": "Concessive clauses ('though...', 'at the expense of') va Conditional ('Ideally, I would opt for...')."
    },
    33: {
        "text": "Both pictures highlight everyday urban commuting, albeit with vastly different environmental and personal impacts. Picture A shows passengers riding a public city bus, which provides an affordable, weather-proof option for long distances, even though rush-hour crowding can be exhausting. Meanwhile, Picture B features a cyclist riding along a dedicated bike lane, combining zero-emission travel with invigorating morning exercise. To promote cycling, municipal authorities should expand protected bike networks and install secure bicycle parking near metro stations.",
        "collocations": [
            {"phrase": "albeit with", "uz": "garchi ... boʻlsa-da"},
            {"phrase": "weather-proof option", "uz": "ob-havoga bogʻliq boʻlmagan qulay tanlov"},
            {"phrase": "zero-emission travel", "uz": "zararli gazlarsiz ekologik qatnov"},
            {"phrase": "invigorating morning exercise", "uz": "tetiklashtiruvchi tonggi mashq"},
        ],
        "structure": "Formal contrast ('albeit with', 'even though') va policy recommendation ('should expand')."
    },
    34: {
        "text": "While both images center on reading, they capture the ongoing transition from tactile print to digital convenience. Picture A displays a classic wooden library filled with physical books, offering a deeply immersive, distraction-free atmosphere that many readers cherish. In contrast, Picture B depicts a sleek digital e-reader capable of storing thousands of volumes with adjustable font sizes, making it indispensable for frequent travellers. Nevertheless, I believe physical libraries will endure as community hubs for quiet study and archival preservation.",
        "collocations": [
            {"phrase": "tactile print", "uz": "qoʻl bilan ushlab oʻqiladigan bosma kitob"},
            {"phrase": "distraction-free atmosphere", "uz": "chalgʻituvchi narsalardan xoli muhit"},
            {"phrase": "indispensable for frequent travellers", "uz": "koʻp sayohat qiluvchilar uchun ajralmas"},
            {"phrase": "endure as community hubs", "uz": "jamiyat markazlari sifatida saqlanib qolmoq"},
        ],
        "structure": "Concessive opening ('While both images...') va predictive closing ('will endure as...')."
    },
    35: {
        "text": "These photographs contrast two distinct philosophies of physical fitness. Picture A portrays an individual training solo in a gym, where structured equipment allows targeted strength building and complete control over one's tempo. On the other hand, Picture B captures an energetic outdoor football match that cultivates teamwork, strategic communication, and camaraderie. Although solo workouts fit unpredictable work hours, team sports keep me far more motivated because friendly competition pushes everyone to perform at their peak.",
        "collocations": [
            {"phrase": "distinct philosophies of", "uz": "...ning ikki xil yondashuvi"},
            {"phrase": "targeted strength building", "uz": "maqsadli jismoniy chiniqish"},
            {"phrase": "cultivates teamwork and camaraderie", "uz": "jamoaviylik va doʻstlikni rivojlantiradi"},
            {"phrase": "perform at their peak", "uz": "eng yuqori darajada harakat qilmoq"},
        ],
        "structure": "Relative clauses ('where structured equipment...') va causal reasoning."
    },
    36: {
        "text": "The two scenes illustrate a sharp divide between modern convenience and traditional culinary culture. Picture A shows a bustling fast-food counter where time-pressed customers grab burgers and fries within minutes, often sacrificing nutritional value for speed. Conversely, Picture B depicts a warm family dinner featuring freshly prepared salads and traditional plov, symbolizing hospitality and unhurried conversation. In Uzbek culture, shared home-cooked meals remain the cornerstone of family bonding, reinforcing generational respect and wellbeing.",
        "collocations": [
            {"phrase": "time-pressed customers", "uz": "vaqti tigʻiz mijozlar"},
            {"phrase": "sacrificing nutritional value for speed", "uz": "tezlik uchun foydalilikdan voz kechmoq"},
            {"phrase": "unhurried conversation", "uz": "shoshmasdan samimiy suhbat"},
            {"phrase": "cornerstone of family bonding", "uz": "oilaviy jipslikning asosiy poydevori"},
        ],
        "structure": "Participle clauses ('featuring freshly prepared...', 'reinforcing...') va high-level nouns."
    },
}
