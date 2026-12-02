def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]


TFNG = [["true", "True"], ["false", "False"], ["ng", "Not Given"]]


# ==============================================================================
# READING MOCK 11
# ==============================================================================

R11_COURSES = [
    ["A", "A — Samarkand Robotics & Embedded Systems Camp (Uzbekistan)"],
    ["B", "B — Tallinn Baltic Cybersecurity & Cloud Boot Camp (Estonia)"],
    ["C", "C — Zurich Alpine Data Science & AI Academy (Switzerland)"],
    ["D", "D — Seoul Interactive Game Design & Graphics Studio (South Korea)"],
]

R11_HEADINGS = [
    ["A", "A. How underwater blades convert lunar currents into electricity"],
    ["B", "B. Why tidal predictability outperforms wind and solar forecasts"],
    ["C", "C. Protecting marine wildlife and surviving saltwater corrosion"],
    ["D", "D. Floating lagoons versus seabed-mounted turbine arrays"],
    ["E", "E. High installation costs and grid connection bottlenecks"],
    ["F", "F. Case studies from Scotland's Pentland Firth"],
    ["G", "G. Integrating tidal power with offshore hydrogen production"],
    ["H", "H. Why tidal turbines have already replaced coal across Europe"],
]

READING_MOCK_11_PARTS = [
    (
        1,
        "Part 1: The Zarafshan River Basin",
        (
            "Rising among the snow-clad peaks and glaciers of Tajikistan's Pamir-Alay range, the Zarafshan "
            "River flows westward for more than eight hundred kilometres across central Uzbekistan. Its "
            "Persian-derived name translates as 'spreader of gold', a reference either to the alluvial gold "
            "once panned from its gravel beds or to the agricultural wealth its waters bring to arid plains. "
            "Long before modern dams existed, engineers carved intricate networks of earthen canals that "
            "transformed the oases of Samarkand and Bukhara into flourishing centres of silk, cotton, and "
            "orchard cultivation.\n\n"
            "Unlike most major rivers, the Zarafshan no longer reaches its original destination, the Amu Darya. "
            "Heavy diversion for irrigation and growing urban demand cause its remaining flow to disappear "
            "into the sandy margins of the Kyzylkum desert near Karakul. In recent decades, rising summer "
            "temperatures have accelerated glacial melt in the upper catchment, creating short-term spring "
            "floods followed by severe late-summer shortages. To safeguard both downstream farmers and fragile "
            "wetland habitats, regional authorities are now lining ageing canals with concrete and installing "
            "automated sensors to monitor water allocation in real time."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "The Zarafshan River begins high in the snow-covered mountains and ___ of Tajikistan.", None, "glaciers", "A2"),
                    (2, "Historically, people collected small amounts of ___ from the river's gravel beds.", None, "gold", "A2"),
                    (3, "Ancient engineers dug networks of ___ to carry water to the oases of Samarkand and Bukhara.", None, "canals", "B1"),
                    (4, "Because so much water is used for farming, the river now vanishes into the Kyzylkum ___.", None, "desert", "A2"),
                    (5, "Faster melting of mountain ice causes spring ___ before water levels drop later in the year.", None, "floods", "B1"),
                    (6, "Authorities are fitting automated ___ along waterways to track how water is shared.", None, "sensors", "B1"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: International Summer Tech Camps",
        (
            "A — Samarkand Robotics & Embedded Systems Camp (Uzbekistan)\n"
            "Designed for high school and first-year university students aged 16 to 20 who want hands-on "
            "experience building autonomous rovers. Participants work in teams of three using microcontrollers, "
            "ultrasonic sensors, and 3D-printed chassis parts. No prior coding background is mandatory, as "
            "introductory Python workshops run during the first week. Tuition and dormitory meals are included, "
            "though students must bring their own laptops.\n\n"
            "B — Tallinn Baltic Cybersecurity & Cloud Boot Camp (Estonia)\n"
            "An intensive three-week residential programme focused on network defence, ethical hacking, and "
            "cryptographic protocols. Applicants must pass an online logic and Linux command-line assessment "
            "before admission. All lab workstations and virtual server credits are supplied by the host "
            "university, and top performers earn vouchers for industry-recognised security certifications.\n\n"
            "C — Zurich Alpine Data Science & AI Academy (Switzerland)\n"
            "Aimed at advanced undergraduates in mathematics, physics, or computer science who already possess "
            "strong linear algebra and Python skills. Students analyse real environmental datasets—including "
            "glacier retreat imagery and weather-station logs—under the mentorship of doctoral researchers. "
            "Full scholarships covering rail travel and accommodation are reserved for applicants from "
            "developing economies.\n\n"
            "D — Seoul Interactive Game Design & Graphics Studio (South Korea)\n"
            "Combines real-time 3D rendering, shader programming, and narrative level design over four weeks. "
            "Selection is based on a short portfolio containing either a playable prototype or original digital "
            "artwork rather than academic transcripts. The studio provides high-spec desktop rigs, VR headsets, "
            "and weekly masterclasses with independent game directors."
        ),
        [
            (
                "match",
                "Read the four summer tech camp descriptions (A-D) and match each question (7-14) to the correct camp.",
                [
                    (7, "Which camp requires candidates to complete a technical test online before being accepted?", R11_COURSES, "B", "B1"),
                    (8, "Which programme expects participants to arrive with their own personal computers?", R11_COURSES, "A", "B1"),
                    (9, "Which academy evaluates applicants using creative samples instead of school grades?", R11_COURSES, "D", "B1"),
                    (10, "Which camp offers full travel and housing funding specifically to students from lower-income countries?", R11_COURSES, "C", "B2"),
                    (11, "Which programme welcomes beginners who have never written computer code before?", R11_COURSES, "A", "B1"),
                    (12, "Which camp awards successful students exam vouchers for professional credentials?", R11_COURSES, "B", "B2"),
                    (13, "Which programme involves analysing scientific records about melting mountain ice?", R11_COURSES, "C", "B2"),
                    (14, "Which camp supplies virtual reality equipment for participants to use during workshops?", R11_COURSES, "D", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Harnessing Tidal Energy Turbines",
        (
            "I. Unlike wind or sunshine, which fluctuate unpredictably with passing weather systems, ocean "
            "tides are governed by the gravitational pull of the Moon and Sun. Engineers can calculate tidal "
            "tables decades in advance to the exact minute. For grid operators struggling to balance "
            "intermittent renewables, this astronomical certainty makes tidal stream energy an unusually "
            "dependable baseload contributor.\n\n"
            "II. Modern tidal stream turbines resemble underwater wind turbines, featuring short, reinforced "
            "blades mounted on a seabed tripod or suspended from a floating platform. Because seawater is "
            "roughly eight hundred times denser than air, a slow-moving current can deliver the same kinetic "
            "force as a gale-force wind. Consequently, tidal rotors can be far more compact than wind "
            "turbines while generating comparable megawatts of electricity.\n\n"
            "III. Operating heavy machinery beneath the ocean surface presents formidable engineering hurdles. "
            "Fast-flowing saltwater accelerates metallic corrosion, while barnacles and algae rapidly foul "
            "moving seals. Developers must also prove that rotating blades do not injure diving seabirds, "
            "seals, or migratory fish. Acoustic deterrents and slow blade-tip speeds are now standard "
            "features, and underwater cameras continuously monitor marine traffic around active arrays.\n\n"
            "IV. Scotland's Pentland Firth—a narrow channel between the Orkney Islands and the Scottish "
            "mainland—hosts the world's largest commercial tidal stream array, known as MeyGen. Since "
            "connecting to the national grid in 2017, its submerged turbines have exported tens of gigawatt-hours "
            "of clean electricity, withstanding winter storms and currents exceeding five metres per second.\n\n"
            "V. Despite technical success, global deployment remains modest because capital costs are steep. "
            "Hiring specialised offshore vessels to anchor foundations in turbulent straits can double project "
            "budgets compared with onshore wind farms. Moreover, the strongest tidal channels often lie far "
            "from major population centres, requiring expensive subsea cables to carry power to urban grids.\n\n"
            "VI. To lower costs and unlock new revenue, several pilot sites now pair tidal arrays with "
            "coastal electrolysers. When local electricity demand dips overnight, surplus tidal power splits "
            "desalinated seawater into green hydrogen, which can be stored in tanks and shipped to fuel "
            "ferries or industrial kilns."
        ),
        [
            (
                "heading",
                "Read the passage (paragraphs I-VI) and choose the correct heading (A-H) for each paragraph (15-20).",
                [
                    (15, "Paragraph I", R11_HEADINGS, "B", "B1"),
                    (16, "Paragraph II", R11_HEADINGS, "A", "B1"),
                    (17, "Paragraph III", R11_HEADINGS, "C", "B2"),
                    (18, "Paragraph IV", R11_HEADINGS, "F", "B1"),
                    (19, "Paragraph V", R11_HEADINGS, "E", "B2"),
                    (20, "Paragraph VI", R11_HEADINGS, "G", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Bilingual Memory Processing",
        (
            "For much of the twentieth century, educators worried that raising children with two languages "
            "might confuse their developing minds and delay vocabulary growth. Modern neuroimaging and "
            "cognitive psychology have decisively overturned that view. Functional MRI scans reveal that in a "
            "bilingual brain, both language systems remain simultaneously active even when a speaker is "
            "conversing in only one tongue. To prevent interference, the brain relies on the prefrontal cortex—a "
            "region responsible for executive control—to inhibit the unused language.\n\n"
            "This constant mental juggling appears to reshape how memories are encoded and retrieved. Studies "
            "of autobiographical memory show that bilingual adults often recall childhood events more vividly "
            "and with richer emotional detail when interviewed in the language they spoke at the time the event "
            "occurred—a phenomenon psychologists term language-dependent memory. For example, someone who grew "
            "up speaking Uzbek at home and later studied engineering in English may describe family recipes "
            "with sensory precision in Uzbek, yet switch effortlessly to English when explaining technical "
            "equations.\n\n"
            "Research also indicates that lifelong bilingualism builds cognitive reserve. Although bilingual "
            "individuals develop age-related brain pathology at the same biological rate as monolinguals, "
            "clinical symptoms of dementia tend to appear four to five years later on average. Researchers "
            "caution, however, that bilingualism is no guarantee of superior memory in every task: bilinguals "
            "occasionally experience slightly slower word retrieval in single-language naming tests because "
            "their mental lexicon spans twice as many entries."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 21-24.",
                [
                    (
                        21,
                        "What do functional MRI scans show about a bilingual person speaking one language?",
                        abc(
                            "The second language shuts down completely during conversation.",
                            "Both languages stay active at the same time in the brain.",
                            "The brain stores each language in a completely separate hemisphere.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "Which part of the brain suppresses the language that is not currently needed?",
                        abc(
                            "The prefrontal cortex",
                            "The auditory brainstem",
                            "The visual cortex",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        23,
                        "What does the term 'language-dependent memory' refer to in the passage?",
                        abc(
                            "Forgetting your first language after moving abroad",
                            "Recalling events more clearly in the language spoken when they happened",
                            "Learning technical vocabulary faster than emotional words",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        24,
                        "Why may bilinguals sometimes take slightly longer to name a single object in tests?",
                        abc(
                            "They have smaller total vocabularies than monolinguals.",
                            "Their memory declines earlier in adulthood.",
                            "Their brains search across a larger combined vocabulary.",
                        ),
                        "c",
                        "C1",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the following statements agree with the information in the passage? Choose True, False, or Not Given.",
                [
                    (25, "Early twentieth-century teachers generally encouraged parents to raise children bilingually.", TFNG, "false", "B1"),
                    (26, "Bilingual speakers can sometimes recall family memories more vividly in their home language.", TFNG, "true", "B1"),
                    (27, "Lifelong bilingualism completely prevents physical ageing changes in brain tissue.", TFNG, "false", "B2"),
                    (28, "People who speak three or more languages show symptoms of dementia even later than bilinguals.", TFNG, "ng", "B2"),
                    (29, "Bilinguals on average experience dementia symptoms several years later than monolinguals.", TFNG, "true", "B2"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: The Ethics of Genetic Screening",
        (
            "Rapid advances in next-generation sequencing have reduced the cost of mapping a human genome "
            "from billions of dollars to less than the price of a smartphone. Consequently, hospitals and "
            "private companies now offer widespread genetic screening—ranging from newborn heel-prick panels "
            "that detect treatable metabolic disorders to direct-to-consumer kits promising insights into "
            "ancestry and disease risk. While early detection can save lives, ethicists warn that technological "
            "capability has outpaced legal and moral safeguards.\n\n"
            "One central dilemma involves predictive testing for late-onset conditions such as Huntington's "
            "disease or certain hereditary cancers, for which preventive cures may not yet exist. Knowing "
            "decades in advance that one carries a high-risk mutation can empower individuals to plan "
            "finances, reproductive choices, or regular medical monitoring. Yet it can also inflict severe "
            "psychological anxiety and strain family relationships, particularly when siblings or children "
            "disagree about whether they wish to know their own shared genetic odds.\n\n"
            "Privacy and discrimination pose equally urgent concerns. Even when national laws prohibit "
            "health insurers from raising premiums based on DNA results, gaps frequently remain for life "
            "insurance, disability cover, or employment in safety-critical sectors. Furthermore, commercial "
            "testing firms sometimes sell anonymised genetic databases to pharmaceutical corporations, "
            "raising questions about informed consent when customers click rapidly through lengthy digital "
            "terms of service.\n\n"
            "Finally, bioethicists highlight the danger of widening global inequality. Most reference genomes "
            "used to train diagnostic algorithms come from populations of European descent, meaning risk "
            "scores can be markedly less accurate for patients from Central Asia, Africa, or Latin America. "
            "Without deliberate investment in diverse genomic biobanks and transparent genetic counselling, "
            "precision medicine risks delivering its greatest benefits to the wealthiest populations while "
            "leaving others misdiagnosed or excluded."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "What has enabled genetic screening to become widely available to hospitals and consumers?",
                        abc(
                            "A dramatic drop in the cost of sequencing a genome",
                            "A ban on traditional blood tests in public clinics",
                            "Universal government subsidies for ancestry kits",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        31,
                        "Why can predictive testing for late-onset conditions create family tension?",
                        abc(
                            "Test results are always kept secret from doctors.",
                            "Relatives may hold opposing views on wanting to know shared genetic risks.",
                            "Insurance companies automatically notify all family members.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        32,
                        "According to the passage, what legal gap often persists despite health-insurance protections?",
                        abc(
                            "Hospitals cannot legally store newborn screening records.",
                            "Patients are forbidden from sharing DNA data with researchers.",
                            "Life insurance and certain jobs may still be affected by genetic data.",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        33,
                        "What concern does the author raise about commercial DNA testing companies?",
                        abc(
                            "They refuse to test samples from outside Europe.",
                            "Customers may unknowingly agree to their data being sold to drug firms.",
                            "Their kits cannot detect any ancestry information.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        34,
                        "Why are current genetic risk scores less reliable for patients from Central Asia or Africa?",
                        abc(
                            "Diagnostic algorithms are mostly built using European reference genomes.",
                            "Next-generation sequencing machines do not work in warm climates.",
                            "Pharmaceutical companies charge higher fees in those regions.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        35,
                        "What is the writer's main conclusion about the future of genetic screening?",
                        abc(
                            "All commercial genetic testing should be permanently banned.",
                            "Diverse biobanks and proper counselling are needed so benefits are shared fairly.",
                            "Newborn metabolic panels are too expensive for public hospitals.",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            )
        ],
    ),
]


# ==============================================================================
# READING MOCK 12
# ==============================================================================

R12_COURSES = [
    ["A", "A — London Investigative Data Journalism Fellowship (UK)"],
    ["B", "B — Nairobi Climate & Environmental Reporting Grant (Kenya)"],
    ["C", "C — Tokyo Multimedia Documentary Residency (Japan)"],
    ["D", "D — Toronto Indigenous & Community Audio Fellowship (Canada)"],
]

R12_HEADINGS = [
    ["A", "A. Replacing concrete drains with permeable parks and wetlands"],
    ["B", "B. Why traditional grey infrastructure fails during cloudbursts"],
    ["C", "C. Storing monsoon rainwater for dry-season irrigation"],
    ["D", "D. Green roofs and roadside bioswales in dense neighbourhoods"],
    ["E", "E. Pioneering sponge-city districts across China"],
    ["F", "F. Financial barriers and maintenance challenges for city councils"],
    ["G", "G. Measuring groundwater recharge with satellite radar"],
    ["H", "H. Banning all residential construction near coastal rivers"],
]

READING_MOCK_12_PARTS = [
    (
        1,
        "Part 1: Shahrisabz and the Ak-Saray Palace",
        (
            "Nestled in a fertile valley south of the Zarafshan mountain range, the historic city of "
            "Shahrisabz is best known as the birthplace of the fourteenth-century conqueror Amir Temur. "
            "Seeking to rival the grandeur of any capital in the Islamic world, Temur ordered craftsmen from "
            "across his empire to build the Ak-Saray, or 'White Palace', starting around 1380. Contemporary "
            "chronicles describe a sprawling complex of reception halls, marble courtyards, and rooftop "
            "cascades fed by mountain aqueducts.\n\n"
            "Today, only the monumental entrance portal survives, yet its twin brick towers still rise nearly "
            "thirty-eight metres above the surrounding gardens. The facade is sheathed in glazed ceramic "
            "tiles arranged in geometric stars and bold Kufic calligraphy proclaiming Temur's authority. "
            "Over the centuries, earthquakes and deliberate demolition by later rulers toppled the main "
            "vaulted arch, leaving the surviving pylons vulnerable to wind and rain. Modern conservation "
            "specialists have stabilised the brick core with steel anchors and carefully reattached fallen "
            "mosaic fragments, ensuring that visitors can still admire the scale of Temur's imperial vision."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "Shahrisabz lies in a fertile ___ to the south of the Zarafshan mountains.", None, "valley", "A2"),
                    (2, "The city is famous as the ___ of the fourteenth-century ruler Amir Temur.", None, "birthplace", "B1"),
                    (3, "Historical accounts mention rooftop water displays supplied by mountain ___.", None, "aqueducts", "B2"),
                    (4, "All that remains of the palace today is its massive entrance ___.", None, "portal", "B1"),
                    (5, "The outer walls are decorated with glazed ceramic ___ in geometric patterns.", None, "tiles", "A2"),
                    (6, "Earthquakes and intentional ___ by later rulers destroyed the central arch.", None, "demolition", "B2"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Global Journalism Fellowships",
        (
            "A — London Investigative Data Journalism Fellowship (UK)\n"
            "A ten-week programme for reporters who want to uncover financial crime and public-sector waste "
            "using Python, SQL, and freedom-of-information requests. Candidates must have at least three "
            "years of newsroom experience and submit two published investigative articles. Fellows receive a "
            "weekly living allowance and dedicated legal-review support before publication.\n\n"
            "B — Nairobi Climate & Environmental Reporting Grant (Kenya)\n"
            "Supports East African and international journalists covering drought resilience, wildlife "
            "corridors, and renewable energy transitions. Rather than a residency in one office, the grant "
            "funds six weeks of independent field reporting across rural communities. Applicants do not need "
            "a university degree in journalism, provided they secure a letter of commissioning from an "
            "editor.\n\n"
            "C — Tokyo Multimedia Documentary Residency (Japan)\n"
            "Brings visual storytellers, drone cinematographers, and interactive web designers together for "
            "four months to produce long-form digital features on urban ageing and disaster preparedness. "
            "Fluency in Japanese is not required because bilingual fixers and translators are assigned to "
            "every fellow. However, participants must bring their own camera bodies and editing laptops.\n\n"
            "D — Toronto Indigenous & Community Audio Fellowship (Canada)\n"
            "Designed for early-career podcast producers and radio journalists telling local stories in "
            "partnership with community elders. The twelve-week fellowship covers studio rental, travel "
            "stipends, and broadcast mentorship, and concludes with a live listening showcase aired on "
            "national public radio."
        ),
        [
            (
                "match",
                "Read the four journalism fellowship descriptions (A-D) and match each question (7-14) to the correct fellowship.",
                [
                    (7, "Which fellowship provides translators so participants do not need to speak the local language?", R12_COURSES, "C", "B1"),
                    (8, "Which programme requires applicants to have worked in a newsroom for three years or more?", R12_COURSES, "A", "B1"),
                    (9, "Which grant allows reporters to travel independently rather than work from a central office?", R12_COURSES, "B", "B2"),
                    (10, "Which fellowship ends with participants' work being broadcast on national radio?", R12_COURSES, "D", "B1"),
                    (11, "Which programme offers legal advice to check stories before they are published?", R12_COURSES, "A", "B2"),
                    (12, "Which residency expects journalists to supply their own filming and computer equipment?", R12_COURSES, "C", "B1"),
                    (13, "Which opportunity accepts candidates without a journalism degree if an editor backs their pitch?", R12_COURSES, "B", "B2"),
                    (14, "Which fellowship focuses on producing audio stories alongside community elders?", R12_COURSES, "D", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Urban Sponge Cities",
        (
            "I. For over a century, urban planners treated rainwater as a nuisance to be expelled as quickly "
            "as possible. Impermeable asphalt roads, concrete pavements, and underground storm sewers were "
            "engineered to funnel runoff straight into nearby rivers. Yet as climate change intensifies "
            "sudden cloudbursts, ageing pipe networks are overwhelmed within minutes, turning city streets "
            "into dangerous flash-flood channels.\n\n"
            "II. In response, landscape architects pioneered the 'sponge city' model, which slows, absorbs, "
            "and filters rainfall where it falls. Instead of burying rivers in concrete culverts, cities "
            "reclaim floodplains as sunken parks, reed wetlands, and terraced retention ponds. During heavy "
            "storms, these green corridors safely swell with water while shielding surrounding apartment "
            "blocks from inundation.\n\n"
            "III. Even densely built historic districts without space for large parks can adopt sponge "
            "principles at street level. Permeable paving stones allow rain to seep into crushed-stone "
            "sub-bases, while roadside 'bioswales'—shallow planted trenches—trap oil and heavy metals from "
            "car tyres. Meanwhile, vegetated rooftops soak up up to half of an average downpour and cool "
            "upper-floor apartments during heatwaves.\n\n"
            "IV. China launched the world's largest sponge-city initiative in 2015, investing billions across "
            "thirty pilot metropolises including Wuhan, Shenzhen, and Jinan. In Wuhan's Yangtze Riverfront "
            "Park, wide marshy terraces have cut peak storm runoff dramatically while creating kilometres of "
            "shaded cycling paths. Several European cities, including Copenhagen and Rotterdam, have "
            "implemented comparable blue-green boulevards.\n\n"
            "V. Absorbing storm surges is only half the benefit; the captured water can also ease summer "
            "droughts. Underground cisterns beneath schoolyards and sports fields store filtered monsoon "
            "rainwater for months, supplying municipal street-cleaning trucks and park irrigation systems "
            "without tapping strained drinking-water reservoirs.\n\n"
            "VI. Scaling the model globally still faces stubborn obstacles. Retrofitting existing streets is "
            "far costlier than designing sponge features into new suburbs, and municipal budgets rarely "
            "reward water utilities for parks managed by separate parks departments. Moreover, bioswales and "
            "permeable pavements clog with silt unless crews inspect and clear them regularly."
        ),
        [
            (
                "heading",
                "Read the passage (paragraphs I-VI) and choose the correct heading (A-H) for each paragraph (15-20).",
                [
                    (15, "Paragraph I", R12_HEADINGS, "B", "B1"),
                    (16, "Paragraph II", R12_HEADINGS, "A", "B2"),
                    (17, "Paragraph III", R12_HEADINGS, "D", "B2"),
                    (18, "Paragraph IV", R12_HEADINGS, "E", "B1"),
                    (19, "Paragraph V", R12_HEADINGS, "C", "B2"),
                    (20, "Paragraph VI", R12_HEADINGS, "F", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: The Psychology of Habit Formation",
        (
            "Roughly forty per cent of daily human actions are not conscious decisions at all, but automatic "
            "habits triggered by familiar environments. Behavioural psychologists describe every habit as a "
            "three-part neurological loop: a cue, a routine, and a reward. When we enter a darkened room (the "
            "cue), we flick the light switch (the routine) and immediately gain visibility (the reward). Over "
            "repeated trials, control shifts from the decision-making prefrontal cortex to the basal ganglia, "
            "an ancient brain structure that executes sequences effortlessly while freeing conscious attention "
            "for novel problems.\n\n"
            "Popular self-help books frequently claim that forming a new habit takes exactly twenty-one days. "
            "However, a landmark 2009 study led by Phillippa Lally at University College London tracked "
            "ninety-six volunteers attempting daily health habits—such as eating fruit at lunch or running "
            "for fifteen minutes—and found wide variation. On average, participants needed sixty-six days "
            "before the behaviour felt automatic, with simple habits taking as little as eighteen days and "
            "complex exercise routines requiring more than two hundred. Crucially, missing a single day did "
            "not derail long-term progress.\n\n"
            "Because neural pathways for old habits are never fully erased, psychologists advise redesigning "
            "environmental cues rather than relying on sheer willpower. Placing running shoes beside the "
            "bed or leaving a book on the pillow leverages context to trigger desired routines, whereas "
            "keeping smartphones out of the bedroom removes the cue for late-night scrolling."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 21-24.",
                [
                    (
                        21,
                        "What role does the basal ganglia play once a habit becomes automatic?",
                        abc(
                            "It erases memories of older routines.",
                            "It runs the behaviour smoothly without requiring conscious thought.",
                            "It blocks environmental cues from reaching the eyes.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "What did Phillippa Lally's 2009 study discover about habit formation?",
                        abc(
                            "Almost everyone forms a new habit in exactly 21 days.",
                            "Missing one day forces a person to restart from zero.",
                            "The time needed varies widely, averaging 66 days.",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        23,
                        "In Lally's study, which type of habit took the longest to become automatic?",
                        abc(
                            "More demanding routines such as regular exercise",
                            "Simple actions such as drinking water at breakfast",
                            "Habits practised only on weekends",
                        ),
                        "a",
                        "B1",
                    ),
                    (
                        24,
                        "Why do psychologists recommend changing physical surroundings rather than using willpower?",
                        abc(
                            "Willpower is controlled by the basal ganglia.",
                            "Old habit circuits remain in the brain and respond to familiar cues.",
                            "Physical objects always make people happier.",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the following statements agree with the information in the passage? Choose True, False, or Not Given.",
                [
                    (25, "About two-fifths of the actions people perform each day are automatic habits.", TFNG, "true", "B1"),
                    (26, "The 21-day rule for forming habits was proved accurate by University College London.", TFNG, "false", "B1"),
                    (27, "All ninety-six volunteers in Lally's study successfully maintained their habits for a full year.", TFNG, "ng", "B2"),
                    (28, "Skipping a habit for one day ruined participants' overall progress in the UCL study.", TFNG, "false", "B1"),
                    (29, "Keeping a phone outside the bedroom can help reduce the cue for late-night screen use.", TFNG, "true", "B1"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Digital Minimalism in a Hyper-Connected Age",
        (
            "Over the past decade, smartphones and algorithmic feeds have transformed spare moments—waiting "
            "for a bus, standing in a queue, or pausing between meetings—into continuous streams of "
            "notifications and short-form video. In response, computer scientist Cal Newport popularised the "
            "philosophy of 'digital minimalism': a deliberate practice of reducing online time to a small "
            "number of carefully chosen tools that genuinely support one's core values, while happily "
            "missing out on everything else.\n\n"
            "Digital minimalists argue that mild moderation tips—such as turning off badge icons or setting "
            "fifteen-minute app timers—rarely succeed on their own. Because social platforms employ teams "
            "of behavioural engineers to maximise engagement through variable rewards and endless scrolling, "
            "human willpower is poorly matched against them. Instead, proponents advocate a thirty-day "
            "'digital declutter', during which optional apps and streaming services are removed entirely "
            "so individuals can rediscover offline hobbies, face-to-face conversation, and uninterrupted "
            "solitude.\n\n"
            "Critics contend that digital minimalism is a luxury easier for tenured professors than for "
            "freelance workers, caregivers, or small-business owners who depend on messaging apps and social "
            "media for their livelihoods. In many emerging economies, a single chat platform functions as "
            "banking, marketplace, and family lifeline all at once, making total disconnection impractical.\n\n"
            "Supporters acknowledge these economic realities, clarifying that minimalism does not mean "
            "rejecting technology altogether. Rather, it encourages treating digital tools like a carpenter's "
            "saw—picked up for a specific, purposeful task and then set back down—instead of a constant "
            "background companion that fragments attention and erodes deep thinking."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "How does the passage define 'digital minimalism'?",
                        abc(
                            "Giving up computers and smartphones permanently",
                            "Focusing only on a few selected digital tools that serve clear personal goals",
                            "Deleting work emails while keeping all entertainment apps",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "Why do digital minimalists believe simple app timers often fail?",
                        abc(
                            "Phone batteries run out before timers activate.",
                            "Platforms are engineered to capture attention using psychological triggers.",
                            "Most users forget how to install timer software.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        32,
                        "What is the main purpose of a thirty-day digital declutter?",
                        abc(
                            "To test which internet provider offers the fastest speed",
                            "To remove optional apps long enough to reconnect with offline activities",
                            "To learn how to code behavioural algorithms",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        33,
                        "What criticism is raised against digital minimalism in the third paragraph?",
                        abc(
                            "It makes smartphones overheat when apps are deleted.",
                            "Many people rely on messaging and social platforms for income and daily services.",
                            "Freelancers spend too much money on offline hobbies.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        34,
                        "Why does the writer compare a digital tool to a carpenter's saw?",
                        abc(
                            "To show it should be used deliberately for a clear task and then put away",
                            "To suggest that technology is dangerous without protective gear",
                            "To argue that manual carpentry is superior to office work",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        35,
                        "Which statement best reflects the overall tone of the passage?",
                        abc(
                            "Strongly hostile toward all modern smartphones",
                            "Balanced, presenting both the philosophy's benefits and its practical limits",
                            "Dismissive of anyone who uses social media for business",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            )
        ],
    ),
]


# ==============================================================================
# READING MOCK 13
# ==============================================================================

R13_COURSES = [
    ["A", "A — Almaty Mountain School English & Ecology Project (Kazakhstan)"],
    ["B", "B — Oaxaca Rural Literacy & Library Initiative (Mexico)"],
    ["C", "C — Cape Town Coastal Youth Coding & STEM Corps (South Africa)"],
    ["D", "D — Phnom Penh Inclusive Arts & Sign Language Programme (Cambodia)"],
]

R13_HEADINGS = [
    ["A", "A. Capturing carbon directly from factory chimneys versus ambient air"],
    ["B", "B. Turning captured gas into rock deep underground"],
    ["C", "C. Why high energy demands make direct air capture costly"],
    ["D", "D. Reusing captured carbon in concrete and synthetic fuels"],
    ["E", "E. Concerns that carbon capture could delay fossil-fuel phase-outs"],
    ["F", "F. Iceland's Orca and Mammoth mineral-storage facilities"],
    ["G", "G. How ocean algae naturally absorb surface carbon dioxide"],
    ["H", "H. Why wind turbines require carbon-capture filters to operate"],
]

READING_MOCK_13_PARTS = [
    (
        1,
        "Part 1: Ecology of the Chimgan Mountains",
        (
            "Rising northeast of Tashkent as part of the western Tien Shan range, the Chimgan Mountains form "
            "a dramatic ecological transition zone between dry steppe lowlands and alpine snowfields. "
            "Anchored by Greater Chimgan Peak at 3,309 metres, the massif intercepts moist westerly winds, "
            "generating heavy winter snowfall that feeds the Chirchik River and supplies drinking water to "
            "millions of residents below.\n\n"
            "As elevation climbs, vegetation shifts through distinct belts. Lower slopes support wild walnut, "
            "almond, and pistachio groves alongside fragrant juniper forests known locally as archa, whose "
            "deep roots bind loose mountain soil and prevent spring landslides. Above the treeline, bright "
            "alpine meadows burst into bloom each May with wild tulips, crocuses, and medicinal herbs before "
            "giving way to bare scree and wind-scoured ridges. Remote rocky valleys within the neighbouring "
            "Ugam-Chatkal Biosphere Reserve still shelter rare wildlife, including the Tien Shan brown bear, "
            "golden eagle, and elusive snow leopard. Conservation rangers now patrol summer grazing trails "
            "to limit overgrazing and protect delicate high-altitude pastures from unregulated tourism."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "Heavy winter ___ in the Chimgan range feeds the Chirchik River below.", None, "snowfall", "A2"),
                    (2, "Wild walnut, almond, and ___ trees grow along the lower mountain slopes.", None, "pistachio", "B1"),
                    (3, "The strong ___ of local juniper trees hold soil together and reduce landslides.", None, "roots", "B1"),
                    (4, "Every May, high mountain ___ are covered with wild tulips and herbs.", None, "meadows", "B1"),
                    (5, "The neighbouring biosphere reserve provides habitat for the golden ___ and snow leopard.", None, "eagle", "A2"),
                    (6, "Park rangers monitor summer trails to prevent ___ by livestock and protect pastures.", None, "overgrazing", "B2"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: International Volunteer Teaching Programmes",
        (
            "A — Almaty Mountain School English & Ecology Project (Kazakhstan)\n"
            "Places fluent English speakers in rural highland schools for eight weeks during the spring term. "
            "Volunteers co-teach conversational English and lead outdoor biodiversity clubs alongside local "
            "biology teachers. Host families provide free room and board, while volunteers pay a modest "
            "placement fee that covers airport transfers and regional bus passes. A formal teaching "
            "certificate is helpful but not required.\n\n"
            "B — Oaxaca Rural Literacy & Library Initiative (Mexico)\n"
            "Recruits bilingual Spanish-English volunteers to run after-school reading workshops and catalogue "
            "community libraries in mountain villages. Placements last three months, and applicants must "
            "demonstrate intermediate Spanish fluency during a video interview. All local accommodation, "
            "meals, and teaching materials are funded by charitable donations.\n\n"
            "C — Cape Town Coastal Youth Coding & STEM Corps (South Africa)\n"
            "Seeks university graduates in computer science, engineering, or physics to mentor secondary "
            "students in Scratch, Python, and basic electronics. Volunteers commit for one academic semester "
            "(sixteen weeks) and must submit a criminal background check prior to arrival. Shared volunteer "
            "apartments near the train line are provided free of charge.\n\n"
            "D — Phnom Penh Inclusive Arts & Sign Language Programme (Cambodia)\n"
            "Pairs creative volunteers with deaf and hard-of-hearing pupils to teach drawing, theatre, and "
            "digital photography. No prior knowledge of Cambodian Sign Language is expected, as an intensive "
            "ten-day orientation course is included upon arrival. Volunteers receive a small monthly meal "
            "stipend, though they must purchase their own international health insurance."
        ),
        [
            (
                "match",
                "Read the four volunteer teaching programmes (A-D) and match each question (7-14) to the correct programme.",
                [
                    (7, "Which programme requires volunteers to speak another language at an intermediate level?", R13_COURSES, "B", "B1"),
                    (8, "Which placement asks participants to hold a university degree in a science or tech subject?", R13_COURSES, "C", "B1"),
                    (9, "Which project combines language lessons with outdoor nature activities?", R13_COURSES, "A", "B1"),
                    (10, "Which programme provides a ten-day training course when volunteers first arrive?", R13_COURSES, "D", "B1"),
                    (11, "Which placement requires candidates to provide a police or background clearance?", R13_COURSES, "C", "B2"),
                    (12, "Which programme charges volunteers a small fee to cover local transport?", R13_COURSES, "A", "B2"),
                    (13, "Which opportunity expects volunteers to arrange their own medical insurance?", R13_COURSES, "D", "B1"),
                    (14, "Which initiative focuses on helping rural communities organise their book collections?", R13_COURSES, "B", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Carbon Capture and Storage Technology",
        (
            "I. To limit global warming, climate scientists emphasise that cutting emissions at the source "
            "must come first, yet certain heavy industries—such as cement, steel, and fertiliser "
            "manufacturing—release carbon dioxide through chemical reactions rather than fuel burning alone. "
            "Point-source carbon capture installs chemical scrubbers directly onto factory flues, trapping "
            "concentrated CO2 before it enters the atmosphere. By contrast, direct air capture (DAC) uses "
            "giant banks of fans to pull ambient air through specialised filters anywhere on Earth.\n\n"
            "II. Filtering carbon dioxide from open air is far harder than scrubbing a smokestack because "
            "CO2 makes up only about 0.04 per cent of the atmosphere. Separating such a dilute gas demands "
            "enormous quantities of electricity and thermal heat to regenerate the chemical sorbents. "
            "Consequently, removing one tonne of CO2 via DAC currently costs several hundred dollars, "
            "making it viable only where abundant zero-carbon energy is cheap.\n\n"
            "III. Once captured, the gas must be kept permanently out of the sky. Rather than storing "
            "compressed gas in tanks, engineers increasingly inject CO2 dissolved in water into porous "
            "basalt rock formations deep beneath the surface. Within two years, natural calcium and "
            "magnesium minerals react with the carbonated fluid to turn the gas into solid carbonate stone.\n\n"
            "IV. Iceland has become the global proving ground for this mineralisation method. Powered by "
            "abundant geothermal steam, the Orca plant began operating in 2021, followed by the much larger "
            "Mammoth facility, which aims to mineralise tens of thousands of tonnes of atmospheric CO2 "
            "annually beneath volcanic lava fields.\n\n"
            "V. Not all captured carbon is buried. Startups now cure precast concrete blocks with waste CO2, "
            "locking the gas inside building materials while strengthening the concrete. Others combine "
            "captured carbon with green hydrogen to synthesise aviation fuels, though critics note that "
            "burning those fuels soon releases the carbon back into the air.\n\n"
            "VI. Environmental economists also warn of 'moral hazard': if oil and coal companies portray "
            "carbon capture as an effortless cure-all, governments may delay phasing out fossil fuels. "
            "Even optimistic projections suggest engineered removal can only offset a small fraction of "
            "hard-to-abate emissions, never replace rapid renewable deployment."
        ),
        [
            (
                "heading",
                "Read the passage (paragraphs I-VI) and choose the correct heading (A-H) for each paragraph (15-20).",
                [
                    (15, "Paragraph I", R13_HEADINGS, "A", "B2"),
                    (16, "Paragraph II", R13_HEADINGS, "C", "B2"),
                    (17, "Paragraph III", R13_HEADINGS, "B", "B1"),
                    (18, "Paragraph IV", R13_HEADINGS, "F", "B1"),
                    (19, "Paragraph V", R13_HEADINGS, "D", "B2"),
                    (20, "Paragraph VI", R13_HEADINGS, "E", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Music Therapy and the Recovering Brain",
        (
            "Long before brain scanners existed, physicians observed that patients recovering from strokes "
            "or neurological injuries sometimes responded to familiar melodies even when they could no longer "
            "form spoken sentences. Today, clinical music therapy is an evidence-based discipline used in "
            "rehabilitation hospitals worldwide. Because musical rhythm, pitch, and emotion engage a "
            "widespread bilateral network—spanning auditory, motor, and limbic regions across both "
            "hemispheres—music can recruit undamaged neural pathways to bypass injured tissue.\n\n"
            "One striking application is Melodic Intonation Therapy for patients with non-fluent aphasia, a "
            "condition caused by damage to Broca's area in the left hemisphere that leaves individuals "
            "unable to speak smoothly despite understanding language. Therapists train patients to sing "
            "short everyday phrases using exaggerated pitch contours while tapping their left hand in "
            "steady rhythm. Singing activates homologous language-capable regions in the intact right "
            "hemisphere, gradually enabling many patients to transition from chanted phrases back to "
            "natural speech.\n\n"
            "Music's steady beat also benefits people with Parkinson's disease, whose damaged basal ganglia "
            "disrupt internal timing and cause shuffling steps or sudden 'freezing' episodes. Listening to "
            "metronome-paced marches provides an external auditory cue that synchronises motor neurons, "
            "helping patients walk with longer, steadier strides. Researchers stress, however, that music "
            "therapy complements rather than replaces physical rehabilitation and medication, and must be "
            "tailored to each patient's personal musical preferences."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 21-24.",
                [
                    (
                        21,
                        "Why can music help people recover from localised brain injuries?",
                        abc(
                            "Music is processed only in the spinal cord.",
                            "Musical activities engage networks across both sides of the brain.",
                            "Listening to music doubles blood pressure in the left ear.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "What is the main symptom of non-fluent aphasia described in the passage?",
                        abc(
                            "Complete loss of hearing in both ears",
                            "Difficulty producing smooth speech despite understanding words",
                            "Inability to recognise familiar faces or songs",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        23,
                        "How does Melodic Intonation Therapy help aphasia patients speak again?",
                        abc(
                            "By stimulating intact regions in the right hemisphere through singing and tapping",
                            "By teaching patients to read sheet music silently",
                            "By replacing spoken language with sign language permanently",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        24,
                        "How does rhythmic music assist patients with Parkinson's disease?",
                        abc(
                            "It repairs damaged cells in the basal ganglia overnight.",
                            "It acts as an external timing signal that steadies their walking stride.",
                            "It eliminates the need for any prescription medication.",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the following statements agree with the information in the passage? Choose True, False, or Not Given.",
                [
                    (25, "Doctors noticed the effects of music on brain-injured patients before modern scanners were invented.", TFNG, "true", "B1"),
                    (26, "Broca's area is located in the right hemisphere of the brain.", TFNG, "false", "B1"),
                    (27, "Patients receiving Melodic Intonation Therapy tap their left hand while singing phrases.", TFNG, "true", "B2"),
                    (28, "Classical violin concertos are more effective for Parkinson's patients than jazz rhythms.", TFNG, "ng", "B2"),
                    (29, "Music therapy is intended to work alongside standard medical and physical treatments.", TFNG, "true", "B1"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: The Future of Cashless Societies",
        (
            "From contactless bank cards to QR-code mobile wallets, digital payments have rapidly displaced "
            "paper banknotes across much of the globe. In Sweden, fewer than ten per cent of retail "
            "transactions now involve physical cash, while in China and parts of East Africa, smartphone "
            "platforms handle everything from street-market vegetables to utility bills. Proponents celebrate "
            "the convenience, faster checkout times, and reduced costs of printing, transporting, and "
            "securing coins and notes.\n\n"
            "Governments also see fiscal advantages. Because electronic transfers leave an auditable digital "
            "trail, shifting away from cash shrinks the informal shadow economy, curbs tax evasion, and "
            "makes it harder for criminal networks to launder illicit profits. During emergencies or "
            "pandemics, state agencies can disburse relief stipends directly into citizens' mobile wallets "
            "within hours rather than weeks.\n\n"
            "Yet consumer advocates and central bankers warn that a completely cashless society carries "
            "serious risks of exclusion. Elderly residents, rural communities with unreliable mobile "
            "coverage, and low-income citizens without formal bank accounts can find themselves locked out "
            "of basic commerce when shops display 'card only' signs. Moreover, every digital transaction "
            "generates granular behavioural data—revealing where people travel, what they eat, and which "
            "causes they support—raising acute surveillance concerns.\n\n"
            "Resilience is another vulnerability. Severe storms, power blackouts, or targeted cyberattacks "
            "can disable payment terminals and cellular networks simultaneously, leaving communities unable "
            "to buy food or fuel. Recognising these dangers, several European countries—including Norway "
            "and Sweden itself—have recently passed or proposed laws guaranteeing citizens the right to pay "
            "with physical cash for essential goods, ensuring banknotes remain a vital backup in an "
            "increasingly digital economy."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "What example does the passage give of Sweden's shift away from physical money?",
                        abc(
                            "Paper banknotes have been completely outlawed since 2020.",
                            "Under a tenth of retail purchases are now made with cash.",
                            "Only tourist attractions are permitted to accept coins.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "Why do governments often favour digital payment systems?",
                        abc(
                            "Electronic records help reduce tax evasion and speed up emergency aid.",
                            "Digital wallets never experience technical failures.",
                            "Mobile networks are cheaper to build than printing presses.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        32,
                        "Who is most likely to be disadvantaged if shops stop accepting cash?",
                        abc(
                            "Frequent international business travellers",
                            "Older people, unbanked citizens, and residents in areas with poor connectivity",
                            "Large supermarket chains and online retailers",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        33,
                        "What privacy issue is associated with cashless transactions?",
                        abc(
                            "Banknotes contain hidden microchips that track shoppers.",
                            "Payment records expose detailed information about individuals' daily lives.",
                            "Shopkeepers must publish all customer receipts online.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        34,
                        "Why can a purely digital payment system be fragile during crises?",
                        abc(
                            "Power outages or cyberattacks can knock out card readers and mobile networks.",
                            "Bank cards melt in extreme summer temperatures.",
                            "Customers forget their passwords during emergencies.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        35,
                        "How have Norway and Sweden responded to the risks of going entirely cashless?",
                        abc(
                            "By banning QR-code payments in grocery stores",
                            "By introducing legal protections for the right to use cash for essentials",
                            "By replacing all national currencies with a single digital coin",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            )
        ],
    ),
]


# ==============================================================================
# READING MOCK 14
# ==============================================================================

R14_COURSES = [
    ["A", "A — Lyon Classical French Pastry & Viennoiserie Intensive (France)"],
    ["B", "B — Chiang Mai Northern Thai Street Food & Herb Lab (Thailand)"],
    ["C", "C — Bologna Artisanal Pasta & Regional Ferments Course (Italy)"],
    ["D", "D — Lima Coastal Ceviche & Sustainable Seafood Workshop (Peru)"],
]

R14_HEADINGS = [
    ["A", "A. Growing custom shapes from agricultural waste and fungal roots"],
    ["B", "B. Why expanded polystyrene remains an environmental headache"],
    ["C", "C. Thermal insulation and shock-absorption performance"],
    ["D", "D. Home composting versus industrial recycling streams"],
    ["E", "E. Scaling production costs to compete with cheap plastics"],
    ["F", "F. Major electronics and furniture brands adopting fungal foam"],
    ["G", "G. Using mushroom proteins to replace dairy cheese in supermarkets"],
    ["H", "H. Prohibiting all cardboard boxes in international shipping"],
]

READING_MOCK_14_PARTS = [
    (
        1,
        "Part 1: Termez and Its Ancient Buddhist Heritage",
        (
            "Positioned on the northern bank of the Amu Darya River near Uzbekistan's southern border, the "
            "oasis city of Termez served for centuries as a vital crossroads of the Silk Road. During the "
            "Kushan Empire between the first and fourth centuries CE, Termez flourished as a major centre of "
            "Buddhist scholarship, attracting monks and pilgrims travelling between northern India, Bactria, "
            "and China.\n\n"
            "Archaeological excavations outside the modern city have uncovered remarkable monuments from this "
            "era. At Kara-Tepe, monks carved multi-roomed monasteries and meditation cells directly into "
            "sandstone hills, while nearby Fayaz-Tepe featured a grand open courtyard ringed by painted "
            "chapels and a towering mud-brick stupa. Excavators have recovered delicate limestone reliefs, "
            "terracotta statues, and inscriptions in Kharosthi and Brahmi scripts that reveal a striking "
            "blend of Indian religious symbolism and Hellenistic artistic proportions. Today, many of these "
            "priceless artefacts are preserved in the Termez Archaeological Museum, offering visitors a vivid "
            "window into Central Asia's multicultural past."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "Ancient Termez stood along the northern ___ of the Amu Darya River.", None, "bank", "A2"),
                    (2, "Under the Kushan Empire, the city became an important hub for Buddhist ___.", None, "scholarship", "B2"),
                    (3, "At Kara-Tepe, monks hollowed out meditation rooms inside ___ hills.", None, "sandstone", "B1"),
                    (4, "The site of Fayaz-Tepe included painted chapels and a tall mud-brick ___.", None, "stupa", "B1"),
                    (5, "Statues and carvings from Termez combine Indian themes with Hellenistic artistic ___.", None, "proportions", "B2"),
                    (6, "Visitors can view the excavated ___ at the Termez Archaeological Museum.", None, "artefacts", "B1"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: International Culinary Arts Courses",
        (
            "A — Lyon Classical French Pastry & Viennoiserie Intensive (France)\n"
            "An eight-week academy programme covering laminated butter doughs, sugar work, and plated "
            "restaurant desserts. Students train in commercial kitchens from 6:30 a.m. daily and must "
            "already hold at least one year of professional bakery or kitchen employment. Chef jackets and "
            "pastry toolkits are provided, though students arrange their own apartments in Lyon.\n\n"
            "B — Chiang Mai Northern Thai Street Food & Herb Lab (Thailand)\n"
            "A two-week immersive course open to enthusiastic home cooks as well as professional chefs. "
            "Participants visit dawn produce markets, grind curry pastes by hand in stone mortars, and cook "
            "over charcoal braziers. No prior culinary experience is needed, and vegetarian adaptations are "
            "taught alongside traditional recipes. Tuition includes boutique guesthouse lodging.\n\n"
            "C — Bologna Artisanal Pasta & Regional Ferments Course (Italy)\n"
            "Focuses on hand-rolled egg pasta, traditional balsamic vinegar ageing, and sourdough bread "
            "making over four weeks. Classes are taught in Italian with live English interpretation, and "
            "all graduates sit a practical assessment judged by master sfogline (pasta makers). Participants "
            "must bring a valid food-hygiene certificate issued in their home country.\n\n"
            "D — Lima Coastal Ceviche & Sustainable Seafood Workshop (Peru)\n"
            "Combines marine conservation lectures with hands-on preparation of Nikkei and coastal Peruvian "
            "seafood dishes. Runs for ten days and includes a guided boat trip with artisanal fishers. "
            "Applicants must submit a short essay explaining their interest in sustainable gastronomy; "
            "knives and aprons are lent for the duration of the workshop."
        ),
        [
            (
                "match",
                "Read the four culinary course descriptions (A-D) and match each question (7-14) to the correct course.",
                [
                    (7, "Which course is suitable for complete beginners who enjoy cooking at home?", R14_COURSES, "B", "B1"),
                    (8, "Which programme requires applicants to have worked in a kitchen for at least a year?", R14_COURSES, "A", "B1"),
                    (9, "Which course asks students to bring proof of food-safety training from their own country?", R14_COURSES, "C", "B2"),
                    (10, "Which workshop includes an excursion on the water with local fishers?", R14_COURSES, "D", "B1"),
                    (11, "Which programme starts classes early in the morning and leaves housing to the student?", R14_COURSES, "A", "B2"),
                    (12, "Which course ends with a hands-on exam evaluated by local pasta experts?", R14_COURSES, "C", "B1"),
                    (13, "Which workshop requires a written statement about environmentally responsible food?", R14_COURSES, "D", "B2"),
                    (14, "Which course offers meat-free versions of its regional dishes as well as accommodation?", R14_COURSES, "B", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Mycelium Biodegradable Packaging",
        (
            "I. Every year, global e-commerce relies on millions of tonnes of expanded polystyrene—commonly "
            "known as Styrofoam—to cushion electronics, wine bottles, and household appliances. Derived from "
            "fossil fuels, polystyrene foam is lightweight and cheap, yet it cannot be economically "
            "recycled in most cities. Fragmenting into persistent microplastics, it clogs landfills and "
            "drifts into coastal waterways for centuries.\n\n"
            "II. Seeking a circular alternative, materials scientists turned to mycelium, the dense "
            "thread-like root network of fungi. Manufacturers mix agricultural byproducts—such as hemp hurds, "
            "rice husks, or sawdust—with fungal spores inside custom plastic moulds. Over five to seven "
            "days in dark, humid chambers, the mycelium digests the plant fibres and binds them into a "
            "solid, velvety block that is then heat-dried to halt further growth.\n\n"
            "III. Laboratory drop tests demonstrate that mycelium composites rival synthetic foam in "
            "absorbing sudden impacts. Because the material traps tiny pockets of air, it also serves as an "
            "effective thermal insulator for chilled pharmaceuticals and meal-kit deliveries, while "
            "naturally resisting ignition without toxic chemical flame retardants.\n\n"
            "IV. Major corporations have already begun replacing polystyrene corners with fungal packaging. "
            "Computer makers ship servers cushioned in custom-grown mycelium trays, and European furniture "
            "retailers have trialled fungal blocks to protect flat-pack mirrors and glassware during ocean "
            "transit.\n\n"
            "V. At the end of its journey, mycelium packaging requires no specialised industrial facility to "
            "break down. Consumers can simply crumble the tray into a garden compost bin or flowerbed, "
            "where soil microbes decompose it completely into harmless organic matter within four to six "
            "weeks.\n\n"
            "VI. Despite its ecological appeal, mycelium foam still costs roughly two to three times as "
            "much to produce as petroleum-based polystyrene. Growing batches over several days consumes "
            "more factory floor space than stamping plastic in seconds, meaning wider adoption depends on "
            "automating growth racks and taxing single-use fossil foams."
        ),
        [
            (
                "heading",
                "Read the passage (paragraphs I-VI) and choose the correct heading (A-H) for each paragraph (15-20).",
                [
                    (15, "Paragraph I", R14_HEADINGS, "B", "B1"),
                    (16, "Paragraph II", R14_HEADINGS, "A", "B2"),
                    (17, "Paragraph III", R14_HEADINGS, "C", "B2"),
                    (18, "Paragraph IV", R14_HEADINGS, "F", "B1"),
                    (19, "Paragraph V", R14_HEADINGS, "D", "B2"),
                    (20, "Paragraph VI", R14_HEADINGS, "E", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Cognitive Load in Learning",
        (
            "In 1988, educational psychologist John Sweller proposed Cognitive Load Theory to explain why "
            "well-meaning instructional materials—crowded slides, dense textbooks, or flashy educational "
            "videos—often leave students overwhelmed. The theory rests on a fundamental architectural "
            "constraint of human memory: whereas long-term memory can store vast schemas of knowledge "
            "indefinitely, working memory can actively manipulate only three to five novel items at once "
            "for a few seconds.\n\n"
            "Sweller divided the mental effort placed on working memory into three categories. Intrinsic "
            "load reflects the inherent complexity of the topic itself, such as balancing chemical equations. "
            "Extraneous load arises from poor instructional design—for example, forcing learners to flip "
            "back and forth between a diagram on page four and its written explanation on page six. Germane "
            "load, by contrast, is the productive mental effort devoted to organising new ideas into "
            "lasting mental frameworks.\n\n"
            "Practical classroom experiments consistently validate these distinctions. Students who study "
            "'worked examples'—step-by-step solved problems—before attempting independent exercises learn "
            "algebra and physics faster than peers thrown directly into trial-and-error problem solving, "
            "because worked examples reduce extraneous searching. Similarly, integrating text labels "
            "directly onto diagrams eliminates the 'split-attention effect'. However, researchers also note "
            "an intriguing reversal: once learners become experts, detailed step-by-step guidance actually "
            "slows them down, a phenomenon called the expertise reversal effect."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 21-24.",
                [
                    (
                        21,
                        "According to Cognitive Load Theory, what is the main limitation of human working memory?",
                        abc(
                            "It can only hold information from visual diagrams, not spoken words.",
                            "It can process only a small number of new items at one time.",
                            "It erases all long-term schemas overnight.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "Which type of cognitive load is caused by confusing page layouts or unnecessary distractions?",
                        abc(
                            "Intrinsic load",
                            "Germane load",
                            "Extraneous load",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        23,
                        "Why do worked examples help beginners master subjects like algebra more quickly?",
                        abc(
                            "They lower wasted mental searching so working memory can focus on core patterns.",
                            "They allow students to skip reading textbooks altogether.",
                            "They double the capacity of long-term memory.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        24,
                        "What happens during the 'expertise reversal effect'?",
                        abc(
                            "Beginners outperform experienced teachers on timed tests.",
                            "Detailed guidance that helps novices becomes a hindrance to advanced learners.",
                            "Students forget everything they learned once they leave school.",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the following statements agree with the information in the passage? Choose True, False, or Not Given.",
                [
                    (25, "John Sweller developed Cognitive Load Theory in the late twentieth century.", TFNG, "true", "B1"),
                    (26, "Long-term memory is strictly limited to holding three to five items at a time.", TFNG, "false", "B1"),
                    (27, "Placing text explanations directly onto a diagram helps reduce split attention.", TFNG, "true", "B2"),
                    (28, "Germane load should be eliminated completely from university lectures.", TFNG, "false", "B2"),
                    (29, "Sweller originally tested his theory with high-school biology classes in Australia.", TFNG, "ng", "B2"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Automation and the Future of Universal Education",
        (
            "Throughout the twentieth century, schooling systems were largely engineered to prepare young "
            "people for stable, predictable careers: master a body of factual knowledge or a technical "
            "trade by age twenty-two, then apply it with modest updates until retirement. Yet rapid "
            "advances in artificial intelligence, robotics, and generative software have begun automating "
            "not only routine factory assembly, but also entry-level coding, legal drafting, and financial "
            "analysis.\n\n"
            "Faced with this shifting labour market, education reformers argue that universal schooling "
            "must pivot from rote memorisation toward adaptability and human-centred judgement. When "
            "algorithms can retrieve facts and summarise reports in milliseconds, the premium shifts to "
            "asking incisive questions, verifying machine outputs for subtle errors, and collaborating "
            "across cultural and disciplinary boundaries. Curricula that integrate ethics, statistical "
            "literacy, and persuasive communication equip students to direct automated tools rather than "
            "be displaced by them.\n\n"
            "Equally urgent is dismantling the assumption that formal education ends in early adulthood. "
            "Economists increasingly advocate modular 'lifelong learning accounts'—publicly backed "
            "vouchers allowing mid-career workers to pause and acquire new credentials in green energy, "
            "eldercare, or data stewardship without sacrificing family income.\n\n"
            "Sceptics caution, however, that technological optimism should not obscure stubborn funding "
            "inequalities. In many regions, schools still lack reliable electricity, trained teachers, or "
            "basic textbooks, let alone AI tutors. Without sustained public investment in foundational "
            "literacy and equitable digital infrastructure, the automation wave risks widening the gulf "
            "between elite graduates who command intelligent systems and vulnerable workers left behind."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "How does current automation differ from earlier waves of industrial mechanisation?",
                        abc(
                            "It affects only agricultural and mining jobs.",
                            "It increasingly performs white-collar tasks such as coding and legal drafting.",
                            "It guarantees that entry-level salaries will double.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "Which skills do education reformers say will matter most alongside AI tools?",
                        abc(
                            "Memorising long lists of historical dates",
                            "Critical questioning, checking machine accuracy, and teamwork",
                            "Typing faster than automated software",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        32,
                        "What is the purpose of 'lifelong learning accounts' mentioned in the third paragraph?",
                        abc(
                            "To let university graduates delay paying taxes forever",
                            "To help adult workers retrain for emerging sectors without losing financial stability",
                            "To replace primary schools with online video games",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        33,
                        "What concern do sceptics raise in the final paragraph?",
                        abc(
                            "AI tutors are too polite to correct students' mistakes.",
                            "Many schools still lack basic resources, risking wider inequality.",
                            "Teachers refuse to use electricity in rural classrooms.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        34,
                        "According to the passage, what did twentieth-century education systems assume?",
                        abc(
                            "Workers would change careers completely every three years.",
                            "Skills learned in youth would remain sufficient for most of a person's working life.",
                            "Every citizen would become a software engineer.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        35,
                        "Which title best summarises the main message of the passage?",
                        abc(
                            "Why Artificial Intelligence Will Replace All Teachers",
                            "Rethinking Lifelong Learning and Equity in an Automated Era",
                            "The Decline of University Degrees in Financial Analysis",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            )
        ],
    ),
]


# ==============================================================================
# READING MOCK 15
# ==============================================================================

R15_COURSES = [
    ["A", "A — Woods Hole Deep-Sea Sensor & ROV Internship (USA)"],
    ["B", "B — Bergen Arctic Kelp & Aquaculture Lab Placement (Norway)"],
    ["C", "C — Townsville Coral Reef Restoration Fellowship (Australia)"],
    ["D", "D — Lisbon Atlantic Cetacean Acoustics Internship (Portugal)"],
]

R15_HEADINGS = [
    ["A", "A. Why batteries are too heavy for long-haul passenger jets"],
    ["B", "B. Producing zero-carbon hydrogen from wind and solar power"],
    ["C", "C. Storing cryogenic liquid fuel inside aircraft fuselages"],
    ["D", "D. Contrasting combustion turbines with electric fuel cells"],
    ["E", "E. Airport refuelling bottlenecks and high green-fuel prices"],
    ["F", "F. Regional commuter flights already testing hydrogen propulsion"],
    ["G", "G. Replacing airport runways with magnetic launch tracks"],
    ["H", "H. Why supersonic kerosene jets produce zero contrails"],
]

READING_MOCK_15_PARTS = [
    (
        1,
        "Part 1: The Aydarkul Lake Oasis",
        (
            "Stretching across more than three thousand square kilometres along the southeastern edge of the "
            "Kyzylkum desert, Aydarkul Lake is one of Uzbekistan's youngest and most unexpected bodies of "
            "water. Until the late 1960s, the Aydar-Arnasay basin was an arid salt depression. Following "
            "exceptionally heavy snowmelt in 1969, Soviet engineers diverted excess floodwater from the "
            "Syr Darya River into the hollow, creating an expansive brackish lake surrounded by golden "
            "dunes and tamarisk scrub.\n\n"
            "Over the past half-century, Aydarkul has evolved into a thriving ecological oasis. Its shallow, "
            "mineral-rich waters support commercial populations of carp, pike-perch, and catfish, providing "
            "vital livelihoods for nearby fishing villages. Every spring and autumn, the reed-fringed "
            "shoreline becomes a critical stopover along the Central Asian flyway, sheltering tens of "
            "thousands of migratory pelicans, cormorants, and flamingos. Today, eco-tourism yurt camps dot "
            "the southern shore, though hydrologists warn that unregulated irrigation withdrawals upstream "
            "could gradually raise salinity levels and threaten the lake's delicate fish stocks."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "Before 1969, the basin that now holds Aydarkul Lake was a dry ___ depression.", None, "salt", "A2"),
                    (2, "Engineers created the lake by diverting extra ___ from the Syr Darya River.", None, "floodwater", "B1"),
                    (3, "Local villages earn a living by catching carp, catfish, and other ___.", None, "fish", "A2"),
                    (4, "During spring and autumn, large flocks of ___ birds rest along the reed-lined shore.", None, "migratory", "B2"),
                    (5, "Travellers staying on the southern shore often sleep in traditional ___ camps.", None, "yurt", "B1"),
                    (6, "Scientists caution that reduced water inflow could increase ___ levels in the lake.", None, "salinity", "B2"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: International Marine Science Internships",
        (
            "A — Woods Hole Deep-Sea Sensor & ROV Internship (USA)\n"
            "A ten-week summer placement for undergraduate engineering and oceanography students. Interns "
            "help calibrate salinity probes and maintain remotely operated vehicles (ROVs) used on research "
            "vessels. Candidates must have completed at least two semesters of university-level physics or "
            "electrical engineering. A weekly stipend and shared dormitory housing are included.\n\n"
            "B — Bergen Arctic Kelp & Aquaculture Lab Placement (Norway)\n"
            "Focuses on cultivating cold-water seaweeds as sustainable animal feed and bio-fertiliser. "
            "Open to biology and environmental science graduates; no prior diving qualification is needed "
            "since sampling is conducted from small research boats. Applicants must submit two academic "
            "reference letters, and round-trip flights within Europe are reimbursed.\n\n"
            "C — Townsville Coral Reef Restoration Fellowship (Australia)\n"
            "Places interns on outer-reef pontoons for eight weeks to monitor heat-tolerant coral "
            "nurseries and map reef biodiversity. Applicants must hold an advanced open-water SCUBA "
            "certification and pass a swim endurance test upon arrival. Dive gear and boat transfers are "
            "supplied, though interns pay for their own international airfare.\n\n"
            "D — Lisbon Atlantic Cetacean Acoustics Internship (Portugal)\n"
            "Trains interns to analyse underwater hydrophone recordings of dolphins and migrating whales "
            "using machine-learning classifiers. All work takes place in a coastal research centre rather "
            "than at sea, making it ideal for candidates prone to seasickness. Fluency in English is "
            "sufficient, and coding experience in Python is strongly preferred."
        ),
        [
            (
                "match",
                "Read the four marine science internship descriptions (A-D) and match each question (7-14) to the correct internship.",
                [
                    (7, "Which internship takes place entirely on land rather than on boats or underwater?", R15_COURSES, "D", "B1"),
                    (8, "Which placement requires a diving qualification and a swimming test?", R15_COURSES, "C", "B1"),
                    (9, "Which programme expects applicants to have studied physics or electrical engineering?", R15_COURSES, "A", "B2"),
                    (10, "Which internship asks candidates to provide two recommendations from university staff?", R15_COURSES, "B", "B1"),
                    (11, "Which placement involves looking after underwater robots and ocean sensors?", R15_COURSES, "A", "B1"),
                    (12, "Which opportunity studies how seaweed can be grown for farming and fertiliser?", R15_COURSES, "B", "B2"),
                    (13, "Which fellowship expects participants to cover their own flights to the host country?", R15_COURSES, "C", "B1"),
                    (14, "Which internship prefers applicants who know how to program in Python?", R15_COURSES, "D", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Green Hydrogen Aviation",
        (
            "I. Commercial aviation accounts for roughly 2.5 per cent of global carbon emissions, yet "
            "decarbonising flight is uniquely difficult. While battery-electric motors work well for cars "
            "and two-seat trainer planes, lithium-ion batteries store over forty times less energy per "
            "kilogram than jet kerosene. A battery pack heavy enough to power a transatlantic airliner "
            "would prevent the aircraft from ever leaving the runway.\n\n"
            "II. Hydrogen offers nearly three times the gravimetric energy density of kerosene and emits "
            "only water vapour when consumed. To be genuinely climate-friendly, however, aviation requires "
            "'green hydrogen'—produced by passing renewable electricity from wind turbines or solar farms "
            "through electrolysers to split pure water into hydrogen and oxygen without fossil fuels.\n\n"
            "III. Despite its light weight, hydrogen occupies four times the volume of jet fuel even when "
            "chilled to minus 253 degrees Celsius as a cryogenic liquid. Because conventional aircraft "
            "wings are far too thin to hold bulky insulated spheres, aerospace engineers must redesign "
            "fuselages with elongated rear pressure bulkheads to house vacuum-jacketed liquid hydrogen "
            "tanks safely.\n\n"
            "IV. Engineers are pursuing two distinct propulsion pathways. For regional turboprops carrying "
            "under eighty passengers, hydrogen fuel cells generate electricity silently to spin electric "
            "propellers. For larger medium-range jets, modified gas turbines burn hydrogen directly, "
            "delivering high thrust while requiring careful combustion-chamber design to curb nitrogen "
            "oxide emissions.\n\n"
            "V. Prototype flights are already leaving the drawing board. Aerospace startups in the United "
            "Kingdom and the United States have flown nineteen-seat commuter aircraft retrofitted with "
            "hydrogen fuel-cell powertrains, demonstrating stable climbs and rapid refuelling turns on "
            "regional airstrips.\n\n"
            "VI. Scaling hydrogen aviation to major hubs still faces daunting economic and logistical "
            "hurdles. Green hydrogen currently costs three to five times more than conventional jet fuel, "
            "and airports worldwide lack cryogenic pipelines, liquefaction plants, and dedicated safety "
            "zones to refuel dozens of wide-body jets every hour."
        ),
        [
            (
                "heading",
                "Read the passage (paragraphs I-VI) and choose the correct heading (A-H) for each paragraph (15-20).",
                [
                    (15, "Paragraph I", R15_HEADINGS, "A", "B1"),
                    (16, "Paragraph II", R15_HEADINGS, "B", "B1"),
                    (17, "Paragraph III", R15_HEADINGS, "C", "B2"),
                    (18, "Paragraph IV", R15_HEADINGS, "D", "B2"),
                    (19, "Paragraph V", R15_HEADINGS, "F", "B1"),
                    (20, "Paragraph VI", R15_HEADINGS, "E", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Growth Mindset Research in Education",
        (
            "In the late 1990s, Stanford psychologist Carol Dweck introduced a distinction that reshaped "
            "contemporary classrooms: the difference between a 'fixed mindset' and a 'growth mindset'. "
            "Students with a fixed mindset view intelligence as an innate, unchangeable trait; "
            "consequently, they often avoid difficult tasks for fear that struggle will expose a lack of "
            "talent. By contrast, learners holding a growth mindset believe intellectual abilities can be "
            "expanded through deliberate practice, effective strategies, and constructive feedback.\n\n"
            "Dweck's early experiments showed that praising children's effort ('You worked hard on that "
            "strategy') rather than their innate smartness ('You're a natural genius') led students to "
            "choose harder puzzles and persist longer after setbacks. Soon, school districts worldwide "
            "adopted growth-mindset posters and workshops. Yet as interventions scaled up, large-scale "
            "replication studies revealed a more nuanced picture: brief motivational assemblies often "
            "produced minimal gains in test scores, and some teachers unintentionally promoted a "
            "'false growth mindset' by praising empty effort even when students used ineffective study "
            "methods.\n\n"
            "Recent meta-analyses clarify when mindset interventions genuinely succeed. Targeted online "
            "modules produce the clearest benefits among lower-achieving students and those transitioning "
            "into challenging secondary or university courses—provided the school environment itself "
            "rewards revision, curiosity, and learning from mistakes rather than ranking pupils solely on "
            "one-off exam scores."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 21-24.",
                [
                    (
                        21,
                        "Why do students with a fixed mindset often avoid challenging assignments?",
                        abc(
                            "They prefer working in noisy group projects.",
                            "They worry that struggling will reveal a lack of natural ability.",
                            "They believe teachers give easier grades for hard tasks.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "In Dweck's early studies, what happened when children were praised for their effort?",
                        abc(
                            "They chose more demanding tasks and kept trying after mistakes.",
                            "They became overconfident and refused to check their answers.",
                            "They stopped listening to teacher feedback.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        23,
                        "What does the author mean by a 'false growth mindset'?",
                        abc(
                            "Praising hard work even when a student's approach is ineffective",
                            "Refusing to display motivational posters in classrooms",
                            "Testing students on subjects they have never studied",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        24,
                        "According to recent meta-analyses, who benefits most from mindset interventions?",
                        abc(
                            "Students who already achieve the highest marks in every subject",
                            "Lower-achieving pupils and students entering tougher academic stages",
                            "Primary school children who do not sit exams",
                        ),
                        "b",
                        "B2",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the following statements agree with the information in the passage? Choose True, False, or Not Given.",
                [
                    (25, "Carol Dweck proposed the concepts of fixed and growth mindsets in the 1990s.", TFNG, "true", "B1"),
                    (26, "Large-scale school assemblies on growth mindset always produced dramatic test-score jumps.", TFNG, "false", "B2"),
                    (27, "Students with a growth mindset believe feedback and strategy can improve their abilities.", TFNG, "true", "B1"),
                    (28, "Growth-mindset interventions work equally well in schools that punish every mistake.", TFNG, "false", "B2"),
                    (29, "Dweck's original studies were funded by the US Department of Education.", TFNG, "ng", "B2"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Regulating Deepfakes and Synthetic Media",
        (
            "Artificial intelligence can now synthesise photorealistic video and clone a human voice from "
            "just three seconds of recorded audio. Known as 'deepfakes', these generative media tools "
            "offer genuine creative benefits: film studios use them to dub actors seamlessly into foreign "
            "languages, and museums animate historical portraits to engage school groups. Yet the same "
            "software has triggered an acute crisis of trust in journalism, politics, and personal "
            "security.\n\n"
            "Malicious actors have deployed voice-cloning scams to impersonate company executives and "
            "trick finance officers into wiring millions of dollars, while fabricated clips of politicians "
            "circulate hours before national elections, too late for traditional fact-checkers to "
            "debunk. Even more damaging, say legal scholars, is the 'liar's dividend': once citizens know "
            "any video can be faked, public figures can dismiss genuine incriminating footage as an "
            "AI fabrication.\n\n"
            "In response, lawmakers and technology firms are testing a two-pronged defence. First, "
            "legislation in the European Union and several US states mandates clear disclosure labels on "
            "synthetic political advertisements and criminalises non-consensual intimate deepfakes. "
            "Second, industry coalitions have developed cryptographic provenance standards—such as C2PA "
            "Content Credentials—that embed tamper-evident digital signatures inside camera hardware at "
            "the moment a real photograph or video is captured.\n\n"
            "Nevertheless, technical experts warn that no single filter can guarantee authenticity. "
            "Watermarks can be stripped by cropping or re-encoding files, and open-source generators run "
            "offline outside platform rules. Ultimately, media-literacy education and independent "
            "journalism remain indispensable alongside legal penalties and cryptographic verification."
        ),
        [
            (
                "mcq",
                "Choose the correct letter (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "What positive use of synthetic media is mentioned in the first paragraph?",
                        abc(
                            "Replacing all live actors in television news broadcasts",
                            "Translating film dialogue smoothly and bringing museum exhibits to life",
                            "Detecting financial fraud inside commercial banks",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "Why are election-related deepfakes particularly difficult to counter?",
                        abc(
                            "They are broadcast exclusively on encrypted radio channels.",
                            "They often spread right before voting, leaving little time for fact-checking.",
                            "Voters prefer fabricated speeches over real interviews.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        32,
                        "What does the term 'liar's dividend' refer to in the passage?",
                        abc(
                            "Profits earned by software companies that sell editing apps",
                            "The ability of wrongdoers to claim real evidence is fake because deepfakes exist",
                            "Fines paid by social platforms for hosting misleading clips",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        33,
                        "How does the C2PA Content Credentials standard help verify real media?",
                        abc(
                            "It attaches a tamper-evident digital signature when a genuine image is recorded.",
                            "It automatically deletes unverified videos from smartphones.",
                            "It blocks users from cropping or resizing photographs.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        34,
                        "Why can watermarks alone not solve the deepfake problem?",
                        abc(
                            "They make video files too large to play on mobile phones.",
                            "They can be removed by re-encoding files, and offline tools bypass platform rules.",
                            "Governments have banned cryptographic signatures in Europe.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        35,
                        "What does the author conclude is needed alongside technical and legal measures?",
                        abc(
                            "A total ban on all open-source AI software",
                            "Media-literacy education and strong independent journalism",
                            "Replacing digital cameras with traditional film photography",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            )
        ],
    ),
]
