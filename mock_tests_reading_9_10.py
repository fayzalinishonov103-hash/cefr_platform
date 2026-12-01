def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]


TFNG = [["true", "True"], ["false", "False"], ["ng", "Not Given"]]


# ==============================================================================
# READING MOCK 9
# ==============================================================================

R9_COURSES = [
    ["A", "A — Kyoto Traditional Architecture & Timber Fellowship (Japan)"],
    ["B", "B — Atacama Astrobiology Field Residency (Chile)"],
    ["C", "C — Venice Lagoon Conservation & Archival Grant (Italy)"],
    ["D", "D — Nordic Arctic Soundscape & Media Lab (Norway)"],
]

R9_HEADINGS = [
    ["A", "A. How heat is extracted from deep rock formations"],
    ["B", "B. Historical origins of volcanic bathing traditions"],
    ["C", "C. Why upfront drilling costs deter smaller municipalities"],
    ["D", "D. Comparing district pipes with individual home boilers"],
    ["E", "E. Managing mineral scaling and seismic monitoring"],
    ["F", "F. Successful urban networks in Paris and Munich"],
    ["G", "G. Integrating geothermal loops with seasonal heat storage"],
    ["H", "H. Why geothermal energy has replaced solar power globally"],
]

READING_MOCK_9_PARTS = [
    (
        1,
        "Part 1: Khiva Ichan-Qala Mud-Brick Architecture",
        (
            "Surrounded by massive crenellated walls in western Uzbekistan, Ichan-Qala is the historic inner "
            "town of Khiva and a UNESCO World Heritage site. Unlike stone monuments in Europe, most of its "
            "mosques, madrasahs, and palaces were constructed from sun-dried mud brick known locally as "
            "pakhsa. Builders mixed alluvial clay from the Amu Darya river basin with chopped straw and water, "
            "then pressed the mixture into wooden moulds and left the blocks to bake under the fierce desert "
            "sun. Because thick earthen walls absorb heat slowly during scorching afternoons and release it "
            "gradually at night, they naturally regulate indoor temperatures without mechanical cooling.\n\n"
            "To protect these porous structures from rare but damaging winter rains, artisans applied a "
            "protective plaster made from clay, sand, and reed fibres. Timber columns carved from durable "
            "elm trees—often resting on stone bases to prevent rising damp—support the shaded verandas known "
            "as ayvans. Today, conservationists face a delicate challenge: modern cement repairs trap moisture "
            "inside the earthen core, causing the historic bricks to crumble. Consequently, restoration teams "
            "now train local apprentices in traditional lime and clay mortar techniques so that Ichan-Qala's "
            "ochre skyline can endure for future generations."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "Most historic buildings in Khiva's inner town were built using sun-dried mud brick called ___.", None, "pakhsa", "A2"),
                    (2, "Local builders combined river clay with water and chopped ___ before shaping the bricks.", None, "straw", "A2"),
                    (3, "Thick earthen walls help ___ interior temperatures naturally between hot days and cool nights.", None, "regulate", "B1"),
                    (4, "Carved wooden columns made of ___ are placed on stone bases to stop dampness from rising.", None, "elm", "B1"),
                    (5, "Using modern ___ for repairs is harmful because it prevents moisture from escaping the walls.", None, "cement", "B1"),
                    (6, "Restoration projects are teaching young ___ traditional mortar methods to preserve the site.", None, "apprentices", "B1"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: International Research & Arts Fellowships",
        (
            "A — Kyoto Traditional Architecture & Timber Fellowship (Japan)\n"
            "Open to architects, structural engineers, and master carpenters with at least five years of "
            "professional practice. Fellows spend six months documenting joinery techniques used in wooden "
            "temples without metal nails. A monthly stipend and shared studio apartment are provided, though "
            "applicants must fund their own international flights. Basic conversational Japanese is strongly "
            "recommended for workshop interviews.\n\n"
            "B — Atacama Astrobiology Field Residency (Chile)\n"
            "Designed for early-career microbiologists and planetary scientists studying extremophile organisms "
            "in hyper-arid soils. Residents conduct sample collection at high-altitude desert stations above "
            "2,400 metres and must pass a medical fitness clearance prior to departure. All travel, laboratory "
            "consumables, and desert accommodation are fully covered by the host institute.\n\n"
            "C — Venice Lagoon Conservation & Archival Grant (Italy)\n"
            "Supports historians, hydrologists, and visual artists investigating how rising tides affect "
            "sixteenth-century Venetian manuscripts and stonework. Grants last twelve weeks and require a "
            "final public exhibition or symposium talk in English. Applicants must hold a postgraduate degree "
            "and submit a letter of affiliation from an accredited museum or university.\n\n"
            "D — Nordic Arctic Soundscape & Media Lab (Norway)\n"
            "Invites composers, acoustic ecologists, and documentary filmmakers to record sub-glacial and "
            "coastal soundscapes during the polar autumn. No formal academic degree is required; selection is "
            "based purely on a portfolio of three audio or film works. The lab supplies hydrophones, cold-weather "
            "gear, and round-trip airfare from Europe."
        ),
        [
            (
                "match",
                "Read the four fellowship descriptions (A-D) and match each question (7-14) to the correct fellowship.",
                [
                    (7, "Which fellowship requires candidates to undergo a health check before travelling?", R9_COURSES, "B", "B1"),
                    (8, "Which program evaluates applicants solely on previous creative work rather than university degrees?", R9_COURSES, "D", "B1"),
                    (9, "Which opportunity expects participants to pay for their own flights to the host country?", R9_COURSES, "A", "B1"),
                    (10, "Which grant asks fellows to present their findings at a public event at the end of their stay?", R9_COURSES, "C", "B1"),
                    (11, "Which residency focuses on living organisms that survive in extremely dry environments?", R9_COURSES, "B", "B2"),
                    (12, "Which program requires a minimum of five years' work experience in its field?", R9_COURSES, "A", "B1"),
                    (13, "Which fellowship lends specialist underwater recording equipment to its participants?", R9_COURSES, "D", "B2"),
                    (14, "Which grant requires an endorsement letter from a recognised academic or cultural institution?", R9_COURSES, "C", "B2"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Deep Geothermal District Heating",
        (
            "I. Beneath many continental cities lies a vast reservoir of thermal energy trapped within porous "
            "sedimentary rock two to four kilometres underground. Unlike shallow heat pumps that warm single "
            "buildings, deep geothermal district heating taps naturally hot aquifers—often between 60°C and "
            "110°C—using paired production and injection wells. Water is pumped to the surface, passes through "
            "a heat exchanger to warm a closed urban pipe network, and is then returned underground to maintain "
            "reservoir pressure.\n\n"
            "II. Several European capitals have already demonstrated that deep geothermal networks can operate "
            "at city scale for decades. In the Paris Basin, more than fifty geothermal plants supply low-carbon "
            "heat to over 250,000 apartments, many of them social housing blocks built in the 1970s. Munich has "
            "pursued a similar strategy in Bavaria's Molasse Basin, aiming to make its entire municipal district "
            "heating system carbon-neutral by 2040.\n\n"
            "III. Despite these successes, expanding geothermal heating faces steep financial barriers. Drilling "
            "a single pair of deep wells can cost between ten and twenty million euros before engineers know "
            "with certainty how much water the rock will yield. For small towns with limited municipal budgets, "
            "the risk of drilling a low-flow 'dry' borehole is often too high without national geological "
            "insurance funds.\n\n"
            "IV. Operating a geothermal loop also demands careful chemical and geophysical oversight. Deep "
            "brines frequently contain dissolved salts and silica that can crystallise inside heat exchangers "
            "and clog pipes, requiring regular descaling and corrosion inhibitors. In addition, operators deploy "
            "sensitive seismometers around injection sites to detect tiny micro-tremors and adjust pumping "
            "rates long before vibrations become noticeable at the surface.\n\n"
            "V. Compared with installing individual electric heat pumps in every flat, centralised geothermal "
            "networks offer clear logistical advantages in dense cities. Residents do not need to sacrifice "
            "balcony space for noisy outdoor compressor units, nor must historic facades be altered. Once the "
            "insulated street mains are laid, switching thousands of households away from fossil gas requires "
            "only a compact heat interface unit in each building's basement.\n\n"
            "VI. Looking ahead, energy planners are pairing deep geothermal wells with underground thermal "
            "energy storage. During summer months, when residential heating demand drops, surplus heat from "
            "waste-incineration plants or solar collectors can be injected back into shallower rock layers. "
            "This stored warmth is then recovered in midwinter, smoothing out seasonal peaks and boosting the "
            "overall efficiency of the urban grid."
        ),
        [
            (
                "heading",
                "Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.",
                [
                    (15, "Choose the most suitable heading for Paragraph I.", R9_HEADINGS, "A", "B1"),
                    (16, "Choose the most suitable heading for Paragraph II.", R9_HEADINGS, "F", "B1"),
                    (17, "Choose the most suitable heading for Paragraph III.", R9_HEADINGS, "C", "B2"),
                    (18, "Choose the most suitable heading for Paragraph IV.", R9_HEADINGS, "E", "B2"),
                    (19, "Choose the most suitable heading for Paragraph V.", R9_HEADINGS, "D", "B2"),
                    (20, "Choose the most suitable heading for Paragraph VI.", R9_HEADINGS, "G", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Dopamine, Reward Prediction & Motivation",
        (
            "In popular media, dopamine is routinely labelled the brain's 'pleasure molecule', supposed to flood "
            "our neural circuits whenever we eat chocolate or receive praise. Neuroscientists, however, have spent "
            "the past three decades dismantling this oversimplification. In landmark experiments during the 1990s, "
            "Wolfram Schultz and his colleagues recorded electrical activity from dopamine-producing neurons in "
            "the midbrain of monkeys. When an animal unexpectedly received a drop of fruit juice, those neurons "
            "fired in a sharp burst. Yet once the monkey learned that a particular tone always preceded the juice, "
            "the burst shifted earlier—occurring at the sound of the tone rather than at the arrival of the drink.\n\n"
            "This observation gave rise to the 'reward prediction error' hypothesis. Rather than measuring raw "
            "enjoyment, dopamine neurons appear to encode the difference between expected and actual outcomes. If "
            "a reward is better than anticipated, dopamine signalling rises, reinforcing the behaviour that led "
            "to it. If the outcome matches expectations, firing remains steady; if an expected reward fails to "
            "materialise, dopamine activity briefly dips below baseline, signalling the brain to update its "
            "predictions.\n\n"
            "Understanding dopamine as a learning and motivation signal rather than a passive pleasure chemical "
            "helps explain several puzzling human behaviours. Slot machines and social media feeds exploit "
            "variable-ratio schedules, delivering unpredictable rewards that repeatedly trigger positive prediction "
            "errors and keep users engaged long after enjoyment fades. Conversely, in clinical depression, "
            "disrupted dopamine signalling often impairs 'wanting'—the willingness to expend effort for future "
            "goals—even when patients report that they can still appreciate pleasant tastes or music in the moment."
        ),
        [
            (
                "mcq",
                "Choose the correct answer based on the text.",
                [
                    (
                        21,
                        "What did Wolfram Schultz's experiments reveal once monkeys learned that a tone predicted juice?",
                        abc(
                            "Dopamine neurons stopped responding to the experiment altogether.",
                            "The burst of dopamine activity moved to the moment the tone sounded.",
                            "The monkeys refused to drink the juice unless the tone was louder.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "According to the reward prediction error hypothesis, when does dopamine activity drop below baseline?",
                        abc(
                            "When a person receives a reward that is larger than expected.",
                            "When an anticipated reward does not actually arrive.",
                            "When a reward matches the exact expectation every single time.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        23,
                        "Why does the author mention slot machines and social media feeds?",
                        abc(
                            "To illustrate how unpredictable rewards repeatedly stimulate dopamine signalling.",
                            "To prove that digital platforms permanently destroy midbrain neurons.",
                            "To argue that variable-ratio schedules produce lasting happiness.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        24,
                        "What does the passage suggest about patients with clinical depression?",
                        abc(
                            "They lose all ability to enjoy music or pleasant food.",
                            "They may struggle to muster effort for goals despite still enjoying immediate sensations.",
                            "Their brains produce excessive dopamine prediction errors during sleep.",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the statements agree with the information in the text? True, False or Not Given.",
                [
                    (25, "Popular media accurately describes dopamine as the primary chemical responsible for physical pleasure.", TFNG, "false", "B2"),
                    (26, "Schultz's 1990s experiments involved measuring electrical activity in monkeys' midbrains.", TFNG, "true", "B2"),
                    (27, "When an outcome is exactly as expected, dopamine firing increases sharply.", TFNG, "false", "B2"),
                    (28, "Schultz was awarded a Nobel Prize specifically for his work on social media addiction.", TFNG, "ng", "B2"),
                    (29, "People can continue using unpredictable apps even after the experience stops feeling enjoyable.", TFNG, "true", "C1"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Ethical Dilemmas of Autonomous Vehicles",
        (
            "When self-driving cars first entered public road trials, ethicists frequently framed their moral "
            "challenges around variations of the classic 'trolley problem': should an autonomous vehicle swerve "
            "into a wall, endangering its passenger, to avoid striking five pedestrians? While such thought "
            "experiments generated lively philosophical debate, automotive engineers increasingly argue that they "
            "misrepresent how real-world driving software operates. Autonomous vehicles do not make dramatic, "
            "last-second moral choices between certain fatalities; instead, their algorithms continuously "
            "calculate probabilities, adjusting speed and lane position milliseconds in advance to minimise "
            "overall collision risk.\n\n"
            "A more pressing ethical issue lies in how risk is distributed across different road users. In dense "
            "urban traffic, a vehicle programmed to leave a wider safety margin around cyclists may inadvertently "
            "edge closer to oncoming cars or slow down traffic behind it. Who decides which statistical "
            "trade-offs are acceptable? In 2017, Germany's Ethics Commission on Automated Driving proposed clear "
            "boundaries: software must never rank human lives based on age, gender, or social status, and "
            "protecting human life must always override the preservation of property or animals. Yet translating "
            "broad principles into millions of lines of sensor-fusion code remains far from straightforward.\n\n"
            "Equally contentious is the question of legal and moral accountability when an automated system fails. "
            "Under traditional traffic law, a human driver is presumed responsible for maintaining control. With "
            "fully autonomous fleets, blame could be fragmented among the sensor manufacturer, the software "
            "developer, the fleet operator, and the municipal authority maintaining road markings. Moreover, "
            "researchers worry about 'moral crumple zones': situations where a human safety operator—tasked with "
            "supervising an automated car that rarely errs—loses focus due to boredom and is then blamed for "
            "failing to intervene within a fraction of a second. Resolving these accountability gaps will be "
            "just as decisive for public trust as perfecting lidar and computer vision."
        ),
        [
            (
                "mcq",
                "Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "Why do automotive engineers criticize framing autonomous vehicle ethics around the 'trolley problem'?",
                        abc(
                            "Real driving software manages continuous probabilities rather than sudden binary choices.",
                            "Self-driving cars are legally forbidden from ever swerving out of their lane.",
                            "Pedestrians are rarely present on roads where autonomous vehicles are tested.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        31,
                        "What problem does the example of giving cyclists a wider safety margin illustrate?",
                        abc(
                            "Cyclists consistently ignore traffic signals around automated cars.",
                            "Reducing risk for one group of road users can increase risk or disruption elsewhere.",
                            "Sensors cannot detect bicycles in narrow urban streets.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        32,
                        "What did Germany's 2017 Ethics Commission conclude about autonomous driving software?",
                        abc(
                            "Algorithms may prioritise younger passengers if a crash is unavoidable.",
                            "Protecting property is equal in importance to protecting human pedestrians.",
                            "Software must not evaluate human lives according to personal characteristics.",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        33,
                        "Why does the author say accountability is 'contentious' for fully autonomous fleets?",
                        abc(
                            "Human passengers always sign waivers freeing manufacturers from liability.",
                            "Responsibility may be split across multiple companies and public agencies.",
                            "Traditional traffic laws already ban commercial autonomous fleets.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        34,
                        "In the third paragraph, what does the phrase 'moral crumple zones' refer to?",
                        abc(
                            "Reinforced car bumpers designed to protect pedestrians during low-speed impacts.",
                            "Software updates that delete crash data after an accident occurs.",
                            "Human supervisors being blamed when an automated system fails too quickly for them to react.",
                        ),
                        "c",
                        "C1",
                    ),
                    (
                        35,
                        "What is the writer's overall conclusion in the final sentence?",
                        abc(
                            "Public confidence depends as much on clear responsibility rules as on sensor technology.",
                            "Lidar and computer vision must be perfected before any legal reforms can begin.",
                            "Human safety operators should be permanently removed from all test vehicles.",
                        ),
                        "a",
                        "C1",
                    ),
                ],
            )
        ],
    ),
]


# ==============================================================================
# READING MOCK 10
# ==============================================================================

R10_COURSES = [
    ["A", "A — Silk Road Cultural & Museum Youth Exchange (Uzbekistan–South Korea)"],
    ["B", "B — Baltic Climate Action & Coastal Youth Summit (Estonia)"],
    ["C", "C — Transatlantic Civic Journalism Fellowship (USA–Germany)"],
    ["D", "D — Alpine Social Entrepreneurship Bootcamp (Switzerland)"],
]

R10_HEADINGS = [
    ["A", "A. Reducing brine waste through zero-liquid-discharge design"],
    ["B", "B. Why freshwater scarcity is driving off-grid desalination"],
    ["C", "C. How solar-thermal stills mimic the natural water cycle"],
    ["D", "D. Overcoming salt crystallisation on evaporator surfaces"],
    ["E", "E. Replacing all municipal reservoirs with ocean barges"],
    ["F", "F. Combining photovoltaic panels with reverse osmosis"],
    ["G", "G. Lowering energy costs for remote island communities"],
    ["H", "H. Public opposition to coastal desalination pipelines"],
]

READING_MOCK_10_PARTS = [
    (
        1,
        "Part 1: Rishtan Blue-Glazed Ceramics in Fergana",
        (
            "Nestled in the fertile Fergana Valley of eastern Uzbekistan, the town of Rishtan has been a "
            "renowned centre of pottery for more than eight centuries. Its fame rests on a distinctive "
            "turquoise and cobalt-blue glaze called ishqor, which sets Rishtan ceramics apart from the earthy "
            "tones found elsewhere in Central Asia. Unlike industrial glazes made from synthetic chemicals, "
            "traditional ishqor is derived from desert plants gathered in late autumn. Artisans burn the dried "
            "shrubs in shallow pits until they form mineral-rich ash, which is then ground with quartz sand "
            "and water into a luminous liquid coating.\n\n"
            "Local potters shape plates, bowls, and tall water jugs on foot-powered wheels using fine reddish "
            "clay dug from nearby riverbanks. After a first firing in a brick kiln, each vessel is hand-painted "
            "with symbolic motifs—pomegranates for abundance, almonds for protection, and flowing geometric "
            "vines—using brushes tipped with goat hair. Once dipped in the plant-ash glaze, the pieces undergo "
            "a second firing that transforms the dull grey coating into a glassy, jewel-like finish. Today, "
            "family workshops welcome international visitors, ensuring this ecological craft continues to thrive "
            "alongside modern commerce."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "Rishtan is famous for its turquoise and cobalt-blue glaze known locally as ___.", None, "ishqor", "A2"),
                    (2, "Traditional glaze ingredients come from burning dried ___ plants in autumn.", None, "desert", "A2"),
                    (3, "The mineral-rich plant ___ is mixed with quartz sand and water to make the liquid coating.", None, "ash", "B1"),
                    (4, "Potters shape their vessels on wheels powered by ___ using reddish riverbank clay.", None, "foot", "B1"),
                    (5, "Artists paint traditional patterns such as pomegranates using brushes made with ___ hair.", None, "goat", "B1"),
                    (6, "A second firing in the brick ___ turns the grey coating into a shiny, glassy surface.", None, "kiln", "B1"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Global Youth Leadership & Exchange Programs",
        (
            "A — Silk Road Cultural & Museum Youth Exchange (Uzbekistan–South Korea)\n"
            "Open to university undergraduates aged 19 to 23 majoring in history, archaeology, or museum "
            "studies. Participants spend four weeks in Tashkent and Seoul curating a bilingual digital exhibit "
            "on ancient trade routes. Tuition and accommodation are covered, while participants pay a small "
            "administrative registration fee of 50 dollars. No prior Korean language skills are required.\n\n"
            "B — Baltic Climate Action & Coastal Youth Summit (Estonia)\n"
            "A ten-day intensive programme in Tallinn for secondary school and university students aged 17 to 21 "
            "who have already led an environmental project in their hometown. Delegates draft policy proposals "
            "on marine plastic reduction and present them to regional mayors. Travel stipends are available "
            "only for applicants from low-income households.\n\n"
            "C — Transatlantic Civic Journalism Fellowship (USA–Germany)\n"
            "Targets young reporters and podcast producers aged 21 to 26 with at least two published articles "
            "or broadcast pieces. Fellows spend three weeks in Berlin and three weeks in Chicago investigating "
            "urban housing and local democracy. Full airfare, housing, and a living allowance are provided; "
            "fluency in English is mandatory, and working German is an advantage.\n\n"
            "D — Alpine Social Entrepreneurship Bootcamp (Switzerland)\n"
            "Designed for aspiring founders aged 20 to 25 who want to launch a community-focused startup. "
            "Teams of four work with venture mentors in Lausanne for two weeks to build a financial model and "
            "pitch deck. Applicants do not need prior business experience, but must submit a 500-word proposal "
            "outlining a local social challenge."
        ),
        [
            (
                "match",
                "Read the four program descriptions (A-D) and match each question (7-14) to the correct program.",
                [
                    (7, "Which program accepts teenagers as young as 17 who have organised a local green initiative?", R10_COURSES, "B", "B1"),
                    (8, "Which opportunity requires applicants to have already published at least two pieces of media work?", R10_COURSES, "C", "B1"),
                    (9, "Which exchange charges a modest 50-dollar fee to register?", R10_COURSES, "A", "B1"),
                    (10, "Which program asks candidates to write a short essay describing a problem in their community?", R10_COURSES, "D", "B1"),
                    (11, "Which fellowship splits its schedule equally between two cities in different continents?", R10_COURSES, "C", "B2"),
                    (12, "Which program is restricted to university students studying specific heritage-related subjects?", R10_COURSES, "A", "B2"),
                    (13, "Which bootcamp groups participants into small teams to prepare an investor presentation?", R10_COURSES, "D", "B2"),
                    (14, "Which summit restricts travel funding strictly to candidates with financial need?", R10_COURSES, "B", "B2"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Solar-Powered Ocean Desalination",
        (
            "I. Nearly two-thirds of the global population experiences severe freshwater shortages for at least "
            "one month each year, particularly in arid coastal regions and small island states. Conventional "
            "desalination plants can turn seawater into drinking water, yet most rely heavily on fossil-fuelled "
            "electricity grids. Expanding off-grid, solar-powered desalination offers a promising way to supply "
            "clean water without increasing carbon emissions.\n\n"
            "II. The simplest solar desalination devices—known as solar stills—replicate the natural hydrological "
            "cycle inside a compact, sealed basin. Sunlight passes through a sloped glass cover, heating shallow "
            "seawater until it evaporates. As pure water vapour rises and touches the cooler glass surface, it "
            "condenses into droplets that trickle down into a collection trough, leaving dissolved salts and "
            "impurities behind.\n\n"
            "III. For larger volumes, engineers increasingly couple photovoltaic (PV) solar arrays with reverse "
            "osmosis membranes. In this setup, solar electricity drives high-pressure pumps that force seawater "
            "through semi-permeable filters, blocking salt ions while allowing water molecules to pass. Battery "
            "banks or variable-speed pumps enable these modular units to keep operating smoothly even when "
            "passing clouds briefly dip solar output.\n\n"
            "IV. A persistent technical hurdle in thermal solar evaporators is salt fouling. As water evaporates "
            "rapidly from a porous absorber pad, concentrated salt crystals can build up on the surface, "
            "blocking sunlight and choking off water flow. Researchers have recently tackled this problem by "
            "designing floating, multi-layered wicks that draw fresh seawater upward by capillary action while "
            "convection currents flush excess salt back down into the ocean.\n\n"
            "V. Beyond energy use, coastal desalination plants face scrutiny over concentrated brine—the salty "
            "by-product pumped back into the sea, which can harm seafloor ecosystems if poorly dispersed. Newer "
            "zero-liquid-discharge solar systems aim to eliminate this waste entirely by evaporating the remaining "
            "brine in secondary crystallisers, recovering valuable minerals such as magnesium, lithium, and table "
            "salt for industrial sale.\n\n"
            "VI. In remote island villages where diesel generators once made water production prohibitively "
            "expensive, containerised solar desalination units are already transforming daily life. Because the "
            "equipment arrives pre-assembled inside a standard shipping container, local technicians can install "
            "and maintain it with minimal training, slashing per-litre water costs compared with imported "
            "bottled supplies."
        ),
        [
            (
                "heading",
                "Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.",
                [
                    (15, "Choose the most suitable heading for Paragraph I.", R10_HEADINGS, "B", "B1"),
                    (16, "Choose the most suitable heading for Paragraph II.", R10_HEADINGS, "C", "B1"),
                    (17, "Choose the most suitable heading for Paragraph III.", R10_HEADINGS, "F", "B2"),
                    (18, "Choose the most suitable heading for Paragraph IV.", R10_HEADINGS, "D", "B2"),
                    (19, "Choose the most suitable heading for Paragraph V.", R10_HEADINGS, "A", "B2"),
                    (20, "Choose the most suitable heading for Paragraph VI.", R10_HEADINGS, "G", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Circadian Rhythms & Adolescent Learning",
        (
            "For generations, teenagers who struggled to wake up for seven-thirty morning lessons were widely "
            "dismissed as lazy or undisciplined. Chronobiologists, however, have demonstrated that adolescent "
            "sleep patterns are driven by a measurable biological shift in the body's internal clock, known as "
            "the circadian rhythm. Around the onset of puberty, the brain's pineal gland delays the evening "
            "release of melatonin—the hormone that signals readiness for sleep—by roughly two hours compared with "
            "pre-adolescent children and most adults. Consequently, a sixteen-year-old who feels wide awake at "
            "eleven at night is not merely resisting bedtime; their physiology genuinely prevents them from "
            "falling asleep earlier.\n\n"
            "This biological delay collides directly with early secondary school schedules. When classes begin "
            "before eight in the morning, teenagers are forced to wake during their biological night, cutting "
            "off the final hours of rapid-eye-movement (REM) sleep that are crucial for memory consolidation and "
            "emotional regulation. Large-scale longitudinal studies in Seattle and Minnesota found that pushing "
            "high school start times back by just fifty-five minutes yielded an average gain of thirty-four "
            "minutes of nightly sleep, accompanied by measurable improvements in attendance, mood, and academic "
            "grades.\n\n"
            "Despite compelling medical evidence, delaying school bells remains politically contentious in many "
            "districts. Administrators point out that staggered bus routes, after-school sports practices, and "
            "older siblings' childcare responsibilities all complicate schedule changes. Even so, sleep "
            "researchers emphasise that aligning education with adolescent biology is one of the most "
            "cost-effective interventions available—provided families also limit bright screen exposure before "
            "bed, which further suppresses natural melatonin production."
        ),
        [
            (
                "mcq",
                "Choose the correct answer based on the text.",
                [
                    (
                        21,
                        "What causes teenagers to feel alert late in the evening according to chronobiologists?",
                        abc(
                            "A deliberate habit of staying up to use social media.",
                            "A biological delay in the evening release of the sleep hormone melatonin.",
                            "A complete absence of circadian rhythms between ages twelve and eighteen.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "Why are early morning school starts particularly harmful to adolescent learning?",
                        abc(
                            "They interrupt late-night REM sleep needed to consolidate memories.",
                            "They prevent teenagers from eating a nutritious breakfast at home.",
                            "They cause the pineal gland to stop producing hormones permanently.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        23,
                        "What happened in Seattle and Minnesota when high schools started 55 minutes later?",
                        abc(
                            "Students stayed up an extra hour later and lost sleep overall.",
                            "Bus transport costs doubled across every school district.",
                            "Students gained an average of 34 minutes of sleep and showed better attendance and grades.",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        24,
                        "What do sleep researchers say is needed alongside later school start times?",
                        abc(
                            "Mandatory afternoon naps for all secondary school students.",
                            "Reducing exposure to bright screens before going to sleep.",
                            "Eliminating competitive after-school sports programmes.",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the statements agree with the information in the text? True, False or Not Given.",
                [
                    (25, "Teenagers' melatonin release shifts roughly two hours later than that of young children.", TFNG, "true", "B2"),
                    (26, "In the Seattle study, students' grades declined after school start times were delayed.", TFNG, "false", "B2"),
                    (27, "All school districts in the United States have now banned classes before 8:30 a.m.", TFNG, "ng", "B2"),
                    (28, "Logistical issues such as bus schedules make changing school start times difficult for administrators.", TFNG, "true", "B2"),
                    (29, "Bright screens before bedtime help boost natural melatonin production in teenagers.", TFNG, "false", "C1"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: The Future of Hybrid & Remote Higher Education",
        (
            "When universities worldwide shifted lectures online during the early 2020s, many commentators "
            "predicted the imminent collapse of the physical campus. Five years on, the reality has proved far "
            "more nuanced. While massive open online courses once promised to democratise elite degrees at "
            "near-zero cost, completion rates for purely self-paced programmes remained stubbornly low, often "
            "hovering below fifteen percent. Students, it turned out, rarely thrive in isolation; they rely on "
            "structured deadlines, peer accountability, and spontaneous conversations outside lecture halls.\n\n"
            "Rather than replacing campuses altogether, digital tools are reshaping how university time is spent. "
            "In a growing number of institutions, traditional one-way lectures—where hundreds of students passively "
            "copy slides—are being recorded in advance and watched asynchronously. Precious in-person hours are "
            "then reserved for small-group seminars, laboratory experiments, and collaborative problem-solving. "
            "Advocates of this 'flipped' hybrid model argue that it respects diverse learning speeds: students can "
            "pause or replay complex derivations at home before testing their understanding face-to-face.\n\n"
            "Yet hybrid education also exposes sharp inequalities that universities cannot afford to ignore. "
            "High-speed broadband, quiet study rooms, and reliable laptops are unevenly distributed, meaning "
            "remote coursework can widen achievement gaps between affluent and low-income learners. Furthermore, "
            "academic staff warn that maintaining both physical and digital learning tracks doubles preparation "
            "workloads unless institutions invest in dedicated instructional designers. The university of the "
            "coming decade will likely remain anchored in physical campuses, but its measure of excellence will "
            "depend on how thoughtfully it blends digital flexibility with human mentorship."
        ),
        [
            (
                "mcq",
                "Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "Why did early predictions about the collapse of physical university campuses fail to come true?",
                        abc(
                            "Governments outlawed online university degrees in most countries.",
                            "Purely self-paced online courses had low completion rates because students need social structure.",
                            "Virtual lectures proved far more expensive to stream than building new lecture halls.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "How does the 'flipped' hybrid model use in-person campus time?",
                        abc(
                            "For interactive seminars, labs, and group problem-solving rather than passive lectures.",
                            "For watching pre-recorded video lectures together in large auditoriums.",
                            "Exclusively for final written examinations at the end of each semester.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        32,
                        "What advantage of asynchronous recorded lectures is mentioned in the second paragraph?",
                        abc(
                            "Students no longer need to buy textbooks or attend laboratories.",
                            "Learners can pause and review difficult explanations at their own pace.",
                            "Professors can teach twice as many courses without extra preparation.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        33,
                        "Why can remote coursework widen the gap between wealthy and low-income students?",
                        abc(
                            "Low-income students are charged higher tuition fees for online modules.",
                            "Access to fast internet, quiet spaces, and good computers is unequal.",
                            "Wealthy students are exempt from completing asynchronous video assignments.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        34,
                        "What concern do university staff raise about running both physical and digital tracks?",
                        abc(
                            "It can double teaching workloads without support from instructional design specialists.",
                            "Students refuse to attend in-person seminars once recordings are available.",
                            "Campus libraries become obsolete when digital materials are uploaded.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        35,
                        "What is the author's main conclusion about the future of higher education?",
                        abc(
                            "Physical campuses will disappear within ten years as degrees move fully online.",
                            "Universities should ban recorded lectures and return strictly to traditional teaching.",
                            "Successful universities will combine physical campuses and mentorship with flexible digital tools.",
                        ),
                        "c",
                        "C1",
                    ),
                ],
            )
        ],
    ),
]
