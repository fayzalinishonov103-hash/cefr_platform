def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]


TFNG = [["true", "True"], ["false", "False"], ["ng", "Not Given"]]


# ==============================================================================
# READING MOCK 16
# ==============================================================================

R16_STUDIOS = [
    ["A", "A — Kengo Timber & Craft Atelier (Kyoto)"],
    ["B", "B — Nordlys Civic & Waterfront Practice (Oslo)"],
    ["C", "C — Tierra Viva Earthen Architecture Lab (Oaxaca)"],
    ["D", "D — Flux Parametric & Acoustic Studio (Rotterdam)"],
]

R16_HEADINGS = [
    ["A", "A. How mist-fed roots dramatically reduce water use"],
    ["B", "B. Historical origins of greenhouse glassmaking"],
    ["C", "C. Why high electricity bills threaten leafy-green profitability"],
    ["D", "D. Tailoring light wavelengths and nutrients for faster growth"],
    ["E", "E. Overcoming nozzle blockages and power-outage risks"],
    ["F", "F. Repurposing disused urban warehouses near consumers"],
    ["G", "G. Why cereal crops thrive better in aeroponic towers"],
    ["H", "H. Comparing root oxygenation in soil, hydroponics, and aeroponics"],
]

READING_MOCK_16_PARTS = [
    (
        1,
        "Part 1: Nurata Chashma Spring",
        (
            "Nestled at the foot of the Nuratau Mountains in central Uzbekistan, the Chashma complex is "
            "centred around a sacred natural spring whose crystal-clear water has sustained desert settlements "
            "for centuries. Emerging from underground limestone fractures at a steady temperature of roughly "
            "nineteen degrees Celsius year-round, the spring feeds an ancient network of stone-lined channels "
            "known as koriz. These subterranean aqueducts, engineered without pumps, carry snowmelt across "
            "kilometres of arid steppe to irrigate orchards of mulberry and pomegranate trees.\n\n"
            "The spring pool itself is home to hundreds of marinka fish, a protected local species that "
            "visitors are strictly forbidden to catch or disturb. Flanking the water stand two historic "
            "mosques—the sixteenth-century Chilustun Mosque, famous for its forty carved wooden pillars, and "
            "the domed Panjvakta Mosque—alongside the ruins of an ancient hilltop fortress attributed to "
            "Alexander the Great. Today, hydrologists monitor the spring's mineral balance and flow rate to "
            "ensure that nearby groundwater extraction for agriculture does not diminish this fragile "
            "desert oasis."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "The Chashma spring emerges from underground ___ fractures at a constant temperature.", None, "limestone", "B1"),
                    (2, "Traditional underground channels called ___ transport water across the dry steppe.", None, "koriz", "B1"),
                    (3, "Water from the spring irrigates local orchards growing pomegranate and ___ trees.", None, "mulberry", "A2"),
                    (4, "Visitors are not allowed to catch or disturb the protected ___ fish living in the pool.", None, "marinka", "A2"),
                    (5, "The nearby Chilustun Mosque is renowned for having forty carved wooden ___.", None, "pillars", "B1"),
                    (6, "Hydrologists track the spring's flow rate and ___ balance to protect the oasis.", None, "mineral", "B1"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Architecture Studios",
        (
            "A — Kengo Timber & Craft Atelier (Kyoto)\n"
            "Specialises in low-rise cultural pavilions and teahouses built from locally harvested cedar and "
            "cypress. The studio avoids steel fasteners wherever possible, collaborating instead with third-generation "
            "joiners. Interns spend their first month sketching hand-cut joints on site before touching CAD "
            "software. Fluency in Japanese is not mandatory, though applicants must submit physical scale-model "
            "photographs with their portfolio.\n\n"
            "B — Nordlys Civic & Waterfront Practice (Oslo)\n"
            "Focuses on climate-resilient libraries, ferry terminals, and public saunas along Norway's fjords. "
            "All buildings are designed to withstand rising storm surges using salt-resistant concrete and "
            "recycled marine aluminium. The practice operates a strict four-day studio week so staff can pursue "
            "independent research on Fridays, and offers paid relocation for European Union citizens.\n\n"
            "C — Tierra Viva Earthen Architecture Lab (Oaxaca)\n"
            "Designs affordable rural clinics and primary schools using compressed earth blocks and lime "
            "plaster. Every commission begins with a two-week community workshop in which local residents help "
            "test regional clay soils and shape design priorities. Because projects are located in remote "
            "mountain villages, candidates must hold a valid manual driving licence.\n\n"
            "D — Flux Parametric & Acoustic Studio (Rotterdam)\n"
            "Combines algorithmic geometry with acoustic engineering to craft concert halls, theatre canopies, "
            "and noise-absorbing highway barriers. Architects work alongside sound physicists using custom "
            "simulation tools written in Python. The studio hires exclusively at senior level—requiring at least "
            "seven years of post-qualification experience—and runs no internship programme."
        ),
        [
            (
                "match",
                "Read the four studio profiles (A-D) and match each question (7-14) to the correct studio.",
                [
                    (7, "Which studio expects applicants to include photos of physical models in their application?", R16_STUDIOS, "A", "B1"),
                    (8, "Which practice gives employees every Friday off from regular studio work for personal research?", R16_STUDIOS, "B", "B1"),
                    (9, "Which studio requires candidates to have a minimum of seven years' experience after qualifying?", R16_STUDIOS, "D", "B1"),
                    (10, "Which studio asks staff to be able to drive a manual-transmission vehicle?", R16_STUDIOS, "C", "B1"),
                    (11, "Which practice involves local villagers in soil testing before finalising building plans?", R16_STUDIOS, "C", "B2"),
                    (12, "Which studio pairs architects with physicists to design spaces around sound control?", R16_STUDIOS, "D", "B2"),
                    (13, "Which practice constructs coastal buildings engineered to resist higher storm tides?", R16_STUDIOS, "B", "B2"),
                    (14, "Which studio trains new arrivals through on-site sketching before letting them use design software?", R16_STUDIOS, "A", "B2"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Aeroponic Indoor Farms",
        (
            "I. Unlike conventional farming or even hydroponics—where plant roots sit submerged in liquid "
            "solution—aeroponics suspends crops in mid-air inside enclosed vertical towers. Because the roots "
            "hang freely in a dark chamber, they absorb oxygen directly from the surrounding air rather than "
            "competing for dissolved oxygen in water. This unrestricted aeration accelerates cellular metabolism "
            "and prevents the root rot that frequently plagues waterlogged beds.\n\n"
            "II. Instead of flooding fields, high-pressure atomisers spray a fine nutrient mist onto the dangling "
            "roots for a few seconds every few minutes. Any excess droplets condense on the tower walls, drain "
            "back into a sterile reservoir, and are filtered for reuse. Commercial trials show that aeroponic "
            "facilities use up to 95 percent less water than open-field agriculture and roughly 40 percent less "
            "than standard hydroponic greenhouses.\n\n"
            "III. Inside climate-controlled chambers, growers replace unpredictable sunlight with narrow-spectrum "
            "LED arrays tuned to specific red and blue wavelengths. By adjusting light recipes alongside mineral "
            "concentrations, operators can shorten harvest cycles for basil, lettuce, and strawberries while "
            "boosting antioxidant levels or crispness on demand. Sensors continuously adjust humidity and carbon "
            "dioxide without requiring chemical pesticides.\n\n"
            "IV. Because aeroponic racks stack vertically and need no fertile topsoil, companies increasingly "
            "install them inside vacant industrial warehouses and former underground car parks. Locating farms "
            "within metropolitan boundaries allows delicate herbs to reach supermarket shelves hours after "
            "harvest, cutting refrigerated freight emissions and eliminating spoilage during long-haul transit.\n\n"
            "V. Yet the technology's greatest asset—its reliance on continuous misting—is also its sharpest "
            "vulnerability. Without soil or standing water to act as a thermal and moisture buffer, roots begin "
            "to desiccate within thirty minutes if a pump fails or a blackout strikes. Moreover, mineral salts "
            "gradually crystallise inside microscopic spray nozzles, forcing technicians to schedule frequent "
            "acid-flush maintenance.\n\n"
            "VI. Financial sustainability poses an equally stubborn hurdle. Powering banks of LEDs, air "
            "conditioners, and dehumidifiers around the clock generates hefty utility bills that have pushed "
            "several high-profile vertical farming start-ups into bankruptcy. Until facilities pair with cheap "
            "off-peak renewable electricity or waste heat from nearby data centres, aeroponic produce will "
            "struggle to match the retail price of field-grown staples."
        ),
        [
            (
                "heading",
                "Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.",
                [
                    (15, "Choose the most suitable heading for Paragraph I.", R16_HEADINGS, "H", "B2"),
                    (16, "Choose the most suitable heading for Paragraph II.", R16_HEADINGS, "A", "B1"),
                    (17, "Choose the most suitable heading for Paragraph III.", R16_HEADINGS, "D", "B2"),
                    (18, "Choose the most suitable heading for Paragraph IV.", R16_HEADINGS, "F", "B1"),
                    (19, "Choose the most suitable heading for Paragraph V.", R16_HEADINGS, "E", "B2"),
                    (20, "Choose the most suitable heading for Paragraph VI.", R16_HEADINGS, "C", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Sleep & Emotional Regulation",
        (
            "Almost everyone recognises that a sleepless night leaves us irritable, yet neuroscientists have "
            "only recently mapped the precise circuitry behind this everyday observation. In a landmark "
            "brain-imaging study, Matthew Walker and colleagues compared healthy adults who had slept normally "
            "with participants kept awake for thirty-five hours. When shown emotionally disturbing photographs, "
            "the sleep-deprived group exhibited a 60 percent surge in reactivity within the amygdala—the deep "
            "brain structure that triggers rapid threat and fear responses.\n\n"
            "Crucially, the problem was not merely an overactive amygdala, but a breakdown in communication "
            "with the medial prefrontal cortex, the region behind the forehead responsible for rational appraisal "
            "and emotional braking. In well-rested participants, strong functional connectivity between these "
            "two areas kept emotional reactions proportionate. After sleep loss, that top-down regulatory "
            "pathway weakened dramatically, leaving the amygdala unchecked.\n\n"
            "Subsequent research has highlighted the specific role of rapid eye movement (REM) sleep in "
            "emotional recovery. During REM, stress-related neurotransmitters such as noradrenaline drop to "
            "their lowest levels of the twenty-four-hour cycle while the brain reactivates recent emotional "
            "memories. This unique neurochemical state appears to strip painful experiences of their visceral "
            "charge, preserving the factual memory while softening the sting. When REM sleep is fragmented—as "
            "frequently occurs in post-traumatic stress disorder or heavy alcohol use—overnight emotional "
            "processing stalls, leaving distressing memories raw."
        ),
        [
            (
                "mcq",
                "Choose the correct answer based on the text.",
                [
                    (
                        21,
                        "What did Walker's brain-imaging study find in participants kept awake for 35 hours?",
                        abc(
                            "Their amygdala became completely unresponsive to disturbing images.",
                            "Their amygdala showed 60 percent stronger reactivity to upsetting photographs.",
                            "Their prefrontal cortex grew larger during the period of wakefulness.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "Why does sleep loss impair emotional control according to the second paragraph?",
                        abc(
                            "The connection between the prefrontal cortex and the amygdala weakens.",
                            "The prefrontal cortex produces excess fear hormones during waking hours.",
                            "Visual information fails to reach the amygdala after thirty-five hours.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        23,
                        "What happens to noradrenaline during healthy REM sleep?",
                        abc(
                            "It spikes to reinforce threat memories for the following day.",
                            "It falls to its lowest daily concentration while memories are reactivated.",
                            "It blocks all factual details from being stored in long-term memory.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        24,
                        "According to the passage, how does fragmented REM sleep affect distressing memories?",
                        abc(
                            "It erases the factual sequence of events completely.",
                            "It prevents the emotional sting from fading overnight.",
                            "It converts painful experiences into pleasant dreams.",
                        ),
                        "b",
                        "B2",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the statements agree with the information in the text? True, False or Not Given.",
                [
                    (25, "In well-rested adults, the medial prefrontal cortex helps moderate amygdala reactions.", TFNG, "true", "B2"),
                    (26, "REM sleep removes both the emotional distress and the factual content of a memory.", TFNG, "false", "B2"),
                    (27, "Participants in Walker's study were all university students aged between 18 and 22.", TFNG, "ng", "B2"),
                    (28, "Heavy alcohol consumption can disrupt the normal continuity of REM sleep.", TFNG, "true", "B2"),
                    (29, "Noradrenaline reaches its highest level during the deepest stage of REM sleep.", TFNG, "false", "C1"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Space Debris Mitigation",
        (
            "More than sixty years of orbital launches have surrounded Earth with a fast-moving cloud of "
            "defunct satellites, spent rocket stages, and millions of paint flecks or metal shards. Travelling "
            "at velocities exceeding 28,000 kilometres per hour in low Earth orbit, even a one-centimetre bolt "
            "carries the kinetic energy of a small car moving at highway speed. Astrophysicist Donald Kessler "
            "warned in 1978 that once orbital density crosses a critical threshold, a single collision could "
            "trigger a self-sustaining chain reaction of fragments—a scenario known as Kessler syndrome—that "
            "might render vital orbital altitudes unusable for generations.\n\n"
            "Preventing this cascade requires two distinct strategies: stopping new litter and actively "
            "removing existing hulks. International guidelines now urge satellite operators to de-orbit "
            "spacecraft within five years of mission completion, either by firing remaining propellant to "
            "burn up in the upper atmosphere or by deploying drag sails that accelerate orbital decay. "
            "However, because these rules remain legally non-binding, compliance among commercial megaconstellations "
            "and state agencies varies widely.\n\n"
            "Active debris removal presents even steeper technical and diplomatic hurdles. Demonstrator missions "
            "have tested harpoons, robotic arms, and magnetic docking plates to capture tumbling dead satellites, "
            "yet grappling an uncooperative, spinning multi-tonne rocket body without creating fresh shrapnel "
            "is extraordinarily delicate. Equally sensitive is the legal regime: under the 1972 Space Liability "
            "Convention, a satellite remains the sovereign property of its launching state forever. No private "
            "company or rival nation may legally touch or de-orbit another country's derelict hardware without "
            "explicit consent—complicated further by fears that debris-capture craft could double as "
            "anti-satellite weapons."
        ),
        [
            (
                "mcq",
                "Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "Why does the author compare a one-centimetre orbital bolt to a small car?",
                        abc(
                            "To show that satellite components are heavier than engineers realise.",
                            "To illustrate how extreme orbital speed makes tiny debris dangerously destructive.",
                            "To argue that rockets should be built from lighter plastic materials.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "What is 'Kessler syndrome' as described in the first paragraph?",
                        abc(
                            "A method for predicting when spent rocket stages will re-enter the atmosphere.",
                            "A self-reinforcing cascade of collisions once debris density becomes too high.",
                            "A legal treaty requiring nations to share orbital tracking radar data.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        32,
                        "Why does compliance with the five-year de-orbiting guideline remain inconsistent?",
                        abc(
                            "Drag sails only function in orbits beyond the Moon.",
                            "Most satellites lack any communication link after launch.",
                            "The international guidelines do not carry binding legal force.",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        33,
                        "What makes capturing a dead rocket body technically hazardous?",
                        abc(
                            "It may be spinning unpredictably and shatter into new fragments if struck.",
                            "Its solar panels emit radiation that blinds robotic cameras.",
                            "Magnetic docking plates only work inside Earth's atmosphere.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        34,
                        "What legal barrier restricts private firms from removing another country's defunct satellite?",
                        abc(
                            "The 1972 Space Liability Convention bans private companies from launching rockets.",
                            "Launching states retain permanent ownership over their space hardware.",
                            "Abandoned satellites automatically become the property of the United Nations.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        35,
                        "Why are governments cautious about foreign debris-removal spacecraft?",
                        abc(
                            "Such vehicles could potentially be repurposed as anti-satellite weapons.",
                            "They consume too much radio bandwidth needed for weather forecasting.",
                            "Their robotic arms frequently fall off during atmospheric re-entry.",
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
# READING MOCK 17
# ==============================================================================

R17_CLUBS = [
    ["A", "A — Tandem Café & Polyglot Table (Berlin)"],
    ["B", "B — Silk Road Bilingual Reading Circle (Almaty)"],
    ["C", "C — Silent Sign & Spoken Exchange (Montreal)"],
    ["D", "D — Tech & Medical Terminology Peer Lab (Online)"],
]

R17_HEADINGS = [
    ["A", "A. How temperature differences between ocean layers drive a turbine"],
    ["B", "B. Why cold, nutrient-rich exhaust water poses ecological and engineering trade-offs"],
    ["C", "C. Comparing open-cycle desalination with closed-cycle ammonia loops"],
    ["D", "D. Why OTEC plants outperform offshore wind turbines in northern seas"],
    ["E", "E. Historical origins of the first thermal sea experiment in 1881"],
    ["F", "F. Using deep-sea cold water for island air conditioning and aquaculture"],
    ["G", "G. Geographic limits restricting OTEC to tropical waters"],
    ["H", "H. Steep capital costs of giant intake pipes in deep water"],
]

READING_MOCK_17_PARTS = [
    (
        1,
        "Part 1: Tashkent Metro Architecture",
        (
            "Opened in 1977 as the first underground railway in Central Asia, the Tashkent Metro was engineered "
            "not only for rapid transit but also to withstand powerful earthquakes. Following the devastating "
            "1966 tremor that reshaped Uzbekistan's capital, Soviet and local architects built shallow, reinforced "
            "stations capable of absorbing intense seismic shocks. Yet beyond its structural resilience, the "
            "network is celebrated worldwide as a subterranean art gallery.\n\n"
            "Each station tells a distinct cultural or scientific story through local marble, granite, and "
            "ceramic reliefs. At Kosmonavtlar, deep-blue glass medallions honour space pioneers, while Alisher "
            "Navoiy displays soaring vaulted domes decorated with turquoise mosaic scenes from classical poetry. "
            "Paxtakor, named after the region's vital cotton harvest, features cheerful floral patterns crafted "
            "from glazed tiles. For more than forty years, photography inside the stations was banned because "
            "the tunnels doubled as civil-defence shelters. Since the restriction was lifted in 2018, "
            "travellers from around the globe have flocked underground to admire these luminous marble halls."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "Tashkent Metro stations were specially reinforced to survive severe ___.", None, "earthquakes", "B1"),
                    (2, "The station dedicated to space exploration features deep-blue ___ medallions.", None, "glass", "A2"),
                    (3, "Alisher Navoiy station is famous for its tall vaulted ___ and poetic mosaics.", None, "domes", "B1"),
                    (4, "Paxtakor station celebrates the local ___ harvest with colourful tilework.", None, "cotton", "A2"),
                    (5, "For decades, taking photos was prohibited because stations also served as civil-defence ___.", None, "shelters", "B1"),
                    (6, "Since 2018, international ___ have been free to photograph the underground stations.", None, "travellers", "B1"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Language Exchange Clubs",
        (
            "A — Tandem Café & Polyglot Table (Berlin)\n"
            "Meets every Thursday evening in a Kreuzberg bookshop café. Participants wear colour-coded badges "
            "showing their native tongue and target language, rotating tables every twenty-five minutes when a "
            "bell rings. No prior registration is required, and entry is free provided attendees purchase at "
            "least one drink from the counter. Absolute beginners are welcome alongside fluent speakers.\n\n"
            "B — Silk Road Bilingual Reading Circle (Almaty)\n"
            "Brings together intermediate and advanced learners of Kazakh, Russian, and English to discuss "
            "contemporary short stories. Members receive a digital PDF ten days before each Sunday meeting and "
            "must prepare three discussion questions in their target language. Group size is capped at fourteen "
            "to ensure everyone speaks; monthly dues cover printed handouts and tea.\n\n"
            "C — Silent Sign & Spoken Exchange (Montreal)\n"
            "Pairs deaf and hard-of-hearing signers with hearing learners of Quebec Sign Language (LSQ) and "
            "French. The first forty-five minutes are conducted strictly without voice—using sign, gesture, "
            "and written notes—before switching to spoken French over snacks. Volunteers must complete a "
            "thirty-minute etiquette orientation prior to their first session.\n\n"
            "D — Tech & Medical Terminology Peer Lab (Online)\n"
            "Designed exclusively for working engineers, nurses, and doctors preparing for international "
            "licensing exams. Weekly ninety-minute video rooms pair professionals from different countries to "
            "rehearse clinical interviews or software architecture reviews. Applicants must verify their "
            "professional credentials before receiving a room link."
        ),
        [
            (
                "match",
                "Read the four club descriptions (A-D) and match each question (7-14) to the correct club.",
                [
                    (7, "Which club limits attendance to a maximum of fourteen people per meeting?", R17_CLUBS, "B", "B1"),
                    (8, "Which exchange operates entirely online for healthcare and engineering specialists?", R17_CLUBS, "D", "B1"),
                    (9, "Which gathering requires attendees to buy a beverage instead of paying an entry fee?", R17_CLUBS, "A", "B1"),
                    (10, "Which club bans spoken conversation during the opening part of each session?", R17_CLUBS, "C", "B1"),
                    (11, "Which group asks members to read a short story and write questions in advance?", R17_CLUBS, "B", "B2"),
                    (12, "Which club uses timed rotations so participants change conversation partners regularly?", R17_CLUBS, "A", "B2"),
                    (13, "Which exchange checks proof of employment or qualifications before granting access?", R17_CLUBS, "D", "B2"),
                    (14, "Which club requires newcomers to attend a short etiquette briefing before joining?", R17_CLUBS, "C", "B2"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Ocean Thermal Energy",
        (
            "I. Ocean Thermal Energy Conversion (OTEC) generates electricity by exploiting the natural "
            "temperature gap between sun-warmed surface water and frigid water pumped from depths of roughly "
            "one kilometre. Because this thermal gradient remains steady day and night regardless of cloud "
            "cover or wind speed, OTEC offers something solar and wind farms cannot: continuous, round-the-clock "
            "baseload power.\n\n"
            "II. The concept relies on a straightforward thermodynamic loop. Warm surface water—around 25°C—passes "
            "through a heat exchanger to boil a low-boiling-point fluid such as ammonia. The expanding vapour "
            "spins a power-generating turbine before encountering icy deep-sea water at 4°C, which condenses "
            "the vapour back into a liquid to repeat the cycle.\n\n"
            "III. In an alternative 'open-cycle' design, warm seawater itself is flash-evaporated inside a "
            "low-pressure vacuum chamber rather than using ammonia. Once the pure steam drives the turbine, "
            "cold deep water condenses it into salt-free drinking water. For remote island nations that import "
            "both diesel fuel and bottled water, this dual output is particularly attractive.\n\n"
            "IV. Yet OTEC faces strict geographic boundaries. The thermal engine only produces net electricity "
            "when the surface-to-deep temperature difference exceeds roughly 20°C. Consequently, viable sites "
            "are confined to a narrow tropical belt within twenty degrees of the equator, leaving temperate "
            "industrial coastlines in Europe or North America unsuitable.\n\n"
            "V. Engineering a commercial plant also demands monumental upfront investment. To supply enough "
            "chilled water, offshore facilities must suspend composite intake pipes up to ten metres wide and "
            "a thousand metres long beneath floating platforms. Surviving hurricane-force waves while preventing "
            "marine organisms from fouling heat exchangers drives construction costs far above conventional "
            "power stations.\n\n"
            "VI. Rather than competing solely on grid electricity, several pilot projects now monetise the cold "
            "deep-sea water itself. After passing through the condenser, the 7°C discharge can chill coastal "
            "hotel air-conditioning loops—slashing electricity demand by 80 percent—or nourish salmon and "
            "seaweed aquaculture farms, though operators must carefully disperse nutrient-rich water to avoid "
            "triggering coastal algal blooms."
        ),
        [
            (
                "heading",
                "Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.",
                [
                    (15, "Choose the most suitable heading for Paragraph I.", R17_HEADINGS, "A", "B1"),
                    (16, "Choose the most suitable heading for Paragraph II.", R17_HEADINGS, "C", "B2"),
                    (17, "Choose the most suitable heading for Paragraph III.", R17_HEADINGS, "B", "B2"),
                    (18, "Choose the most suitable heading for Paragraph IV.", R17_HEADINGS, "G", "B1"),
                    (19, "Choose the most suitable heading for Paragraph V.", R17_HEADINGS, "H", "B2"),
                    (20, "Choose the most suitable heading for Paragraph VI.", R17_HEADINGS, "F", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Mirror Neurons & Empathy",
        (
            "In the early 1990s, neurophysiologists at the University of Parma noticed something unexpected while "
            "recording single neurons in the premotor cortex of macaque monkeys. A group of cells fired not "
            "only when a monkey reached out to grasp a peanut, but also when the animal sat completely still "
            "and watched a researcher pick up the peanut. Dubbed 'mirror neurons', these cells quickly captured "
            "the public imagination as the supposed neural foundation of human empathy, language, and imitation.\n\n"
            "Over the following decades, however, cognitive neuroscientists urged greater caution. Direct "
            "single-cell recordings in humans are rare, and functional MRI scans—which average activity across "
            "millions of neurons—cannot prove that identical cells fire during both action and observation. "
            "Moreover, critics point out that mirror neurons in monkeys respond primarily to goal-directed "
            "motor actions like grasping or tearing, rather than abstract emotional states such as grief or "
            "compassion.\n\n"
            "Today, most researchers view mirror mechanisms as one helpful component within a much broader "
            "social brain network. Observing someone wince in pain activates parts of our own somatosensory "
            "and insular cortices, giving us an immediate visceral cue. Yet genuine empathy also requires "
            "perspective-taking regions in the prefrontal and temporal lobes to distinguish our own feelings "
            "from another person's—preventing us from simply panicking whenever someone nearby is distressed."
        ),
        [
            (
                "mcq",
                "Choose the correct answer based on the text.",
                [
                    (
                        21,
                        "What surprised researchers in Parma during their 1990s macaque experiments?",
                        abc(
                            "Certain premotor neurons fired both when acting and when watching someone else act.",
                            "Monkeys refused to eat peanuts unless a researcher demonstrated first.",
                            "Mirror neurons were found exclusively in the visual cortex of adult macaques.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        22,
                        "Why do critics question claims about mirror neurons in humans?",
                        abc(
                            "Human brains lack a premotor cortex entirely.",
                            "Standard MRI scans lack the resolution to isolate single-neuron firing.",
                            "Macaque monkeys show stronger empathy than human adults.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        23,
                        "What limitation of monkey mirror neurons is noted in the second paragraph?",
                        abc(
                            "They fire only during sleep and rest.",
                            "They mainly track physical motor goals rather than complex emotions.",
                            "They stop responding after the animal reaches adulthood.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        24,
                        "According to the final paragraph, why are prefrontal and temporal regions essential for empathy?",
                        abc(
                            "They help separate our own emotional state from that of the person we observe.",
                            "They block all activity in the insular cortex when someone is in pain.",
                            "They replace mirror neurons in people who study social psychology.",
                        ),
                        "a",
                        "C1",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the statements agree with the information in the text? True, False or Not Given.",
                [
                    (25, "Mirror neurons were initially discovered accidentally while studying macaque monkeys.", TFNG, "true", "B2"),
                    (26, "Functional MRI scans can easily track the activity of individual human mirror neurons.", TFNG, "false", "B2"),
                    (27, "The Parma researchers later won a major European neuroscience prize in 2004.", TFNG, "ng", "B2"),
                    (28, "Watching another person wince can trigger activity in our own pain-related brain areas.", TFNG, "true", "B2"),
                    (29, "Modern neuroscientists generally agree that mirror neurons alone explain all human empathy.", TFNG, "false", "C1"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Algorithmic Fairness in Hiring",
        (
            "Faced with thousands of online applications for a single vacancy, major employers increasingly "
            "rely on automated screening software to rank CVs, score video interviews, and predict job tenure. "
            "Proponents argue that algorithms strip away human fatigue and snap prejudices—such as favouring "
            "candidates who share a recruiter's alma mater or hobby. In theory, a mathematical model evaluates "
            "every applicant against the exact same criteria, promising faster and more meritocratic hiring.\n\n"
            "In practice, machine-learning systems frequently inherit and amplify historical inequalities. "
            "Because supervised models are trained on past hiring records, any bias embedded in a company's "
            "previous decisions becomes a statistical rule for the future. In a widely cited case, an experimental "
            "recruitment tool downgraded CVs containing the word 'women's'—as in 'women's chess club'—simply "
            "because the firm's past engineering hires had been predominantly male. Removing explicit gender or "
            "ethnicity fields rarely solves the issue, since algorithms swiftly infer demographics from proxy "
            "variables such as postcode, graduation year, or phrasing style.\n\n"
            "Addressing these pitfalls demands more than technical tweaks. Computer scientists have proposed "
            "dozens of mathematical definitions of 'fairness'—for instance, ensuring equal selection rates "
            "across groups versus equal accuracy for qualified candidates—yet proving that these definitions "
            "often contradict one another mathematically. Regulators are therefore shifting toward mandatory "
            "external audits and transparency rules, requiring employers to disclose when automated tools "
            "screen applicants and to preserve a meaningful human review before any candidate is rejected."
        ),
        [
            (
                "mcq",
                "Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "What advantage do supporters claim automated hiring tools offer over human recruiters?",
                        abc(
                            "They apply consistent criteria without fatigue or personal affinity bias.",
                            "They guarantee every applicant receives detailed written feedback.",
                            "They eliminate the need for companies to conduct any interviews.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        31,
                        "Why did the experimental recruitment tool penalise CVs mentioning 'women's'?",
                        abc(
                            "Programmers intentionally coded a rule to exclude female applicants.",
                            "It learned patterns from historical data in which most past hires were men.",
                            "The software failed to recognise words containing apostrophes.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        32,
                        "Why is simply deleting gender and ethnicity from CVs insufficient to prevent bias?",
                        abc(
                            "Algorithms can still deduce demographic traits from indirect clues like postcodes.",
                            "Employers are legally required to ask for photographs on every application.",
                            "Machine-learning models stop functioning if personal fields are left blank.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        33,
                        "What challenge do computer scientists face when defining 'algorithmic fairness'?",
                        abc(
                            "No mathematical formula can measure selection rates accurately.",
                            "Different plausible fairness definitions can be mathematically incompatible.",
                            "Recruiters refuse to use software that takes more than one second to run.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        34,
                        "What approach are regulators increasingly adopting toward automated hiring?",
                        abc(
                            "Banning all digital CV submissions across major industries.",
                            "Mandating independent audits, disclosure, and human oversight.",
                            "Requiring every company to build its own recruitment software from scratch.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        35,
                        "Which statement best reflects the overall tone of the passage?",
                        abc(
                            "Optimistic that algorithms will soon replace all human managers.",
                            "Balanced, contrasting efficiency gains with structural bias and governance challenges.",
                            "Dismissive of both human recruiters and statistical auditing methods.",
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
# READING MOCK 18
# ==============================================================================

R18_GRANTS = [
    ["A", "A — Alpine Neuroimaging Early-Career Fellowship (Zurich)"],
    ["B", "B — Sahel Vector-Borne Disease Field Award (Dakar)"],
    ["C", "C — Baltic Rare-Disease Genomics Consortium Grant (Helsinki)"],
    ["D", "D — Pacific Clinical Trial Innovation Stipend (Melbourne)"],
]

R18_HEADINGS = [
    ["A", "A. Why electric vehicles can act as mobile grid batteries"],
    ["B", "B. Historical collapse of nineteenth-century coal networks"],
    ["C", "C. How variable solar and wind output destabilises grid frequency"],
    ["D", "D. Using dynamic pricing to shift household appliance demand"],
    ["E", "E. Why smart meters always increase residential electricity bills"],
    ["F", "F. Balancing regional surpluses via high-voltage interconnectors"],
    ["G", "G. Cybersecurity risks of millions of connected grid sensors"],
    ["H", "H. Forecasting cloud cover and wind gusts with machine learning"],
]

READING_MOCK_18_PARTS = [
    (
        1,
        "Part 1: Fergana Valley Walnut Forests",
        (
            "High on the humid mountain slopes bordering the Fergana Valley grow ancient wild walnut forests "
            "that botanists regard as a living genetic treasure. Unlike commercial orchards planted with uniform "
            "clones, these wild groves harbour extraordinary natural diversity, including trees resistant to "
            "drought, frost, and fungal blight. Scattered among the towering walnuts are wild apple, pistachio, "
            "and almond trees that once supplied seeds along the Silk Road.\n\n"
            "For generations, mountain families have harvested the autumn nuts for food, cooking oil, and "
            "natural timber dye. In recent decades, however, overgrazing by livestock and illegal firewood "
            "cutting have prevented young seedlings from taking root, leaving an ageing canopy with few "
            "replacements. To reverse this decline, forestry cooperatives now fence off vulnerable slopes "
            "during spring and pay local shepherds to graze herds on lower pastures. Scientists are also "
            "cataloguing wild walnut DNA so that future breeders can strengthen global crops against rising "
            "temperatures."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "The mountain walnut groves contain rare trees naturally resistant to frost and ___.", None, "drought", "B1"),
                    (2, "Alongside walnuts, wild pistachio, apple, and ___ trees grow on the slopes.", None, "almond", "A2"),
                    (3, "Local communities traditionally press the autumn nuts to produce food and cooking ___.", None, "oil", "A2"),
                    (4, "Excessive grazing by ___ has stopped young walnut seedlings from surviving.", None, "livestock", "B1"),
                    (5, "Forestry cooperatives erect fences in ___ to protect regenerating slopes.", None, "spring", "A2"),
                    (6, "Researchers are recording wild walnut ___ to help breed more climate-resilient crops.", None, "DNA", "B1"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Medical Research Grants",
        (
            "A — Alpine Neuroimaging Early-Career Fellowship (Zurich)\n"
            "Supports postdoctoral physicists and neuroscientists developing ultra-high-resolution MRI sequences "
            "for early Parkinson's detection. The two-year award covers full salary plus CHF 40,000 in scanner "
            "time, but provides no funding for animal experiments. Applicants must have defended their PhD "
            "within the past four years.\n\n"
            "B — Sahel Vector-Borne Disease Field Award (Dakar)\n"
            "Funds epidemiologists and entomologists testing community-led malaria prevention in rural clinics. "
            "Grantees must spend at least seven months per year stationed in West Africa and collaborate directly "
            "with local health ministries. Fluency in French is mandatory; no PhD is required if candidates hold "
            "a medical degree and five years of field experience.\n\n"
            "C — Baltic Rare-Disease Genomics Consortium Grant (Helsinki)\n"
            "Invites bioinformaticians and clinical geneticists to analyse anonymised whole-genome datasets from "
            "three Nordic hospitals. All code and summary findings must be published in open-access repositories "
            "within six months of project completion. Travel budgets are minimal because work is conducted "
            "remotely on secure cloud servers.\n\n"
            "D — Pacific Clinical Trial Innovation Stipend (Melbourne)\n"
            "Targets biostatisticians designing adaptive clinical trials that shorten approval timelines for "
            "paediatric cancer therapies. Recipients receive mentorship from regulatory specialists and travel "
            "allowances to attend ethics boards across Australia and New Zealand. Open exclusively to citizens "
            "or permanent residents of Pacific Rim nations."
        ),
        [
            (
                "match",
                "Read the four grant descriptions (A-D) and match each question (7-14) to the correct grant.",
                [
                    (7, "Which grant prohibits spending funds on research involving laboratory animals?", R18_GRANTS, "A", "B1"),
                    (8, "Which award requires recipients to speak French and live in West Africa for most of the year?", R18_GRANTS, "B", "B1"),
                    (9, "Which grant obliges researchers to share their software and results publicly online?", R18_GRANTS, "C", "B1"),
                    (10, "Which stipend is restricted to citizens or permanent residents of Pacific Rim countries?", R18_GRANTS, "D", "B1"),
                    (11, "Which fellowship is only open to candidates who finished their doctorate recently?", R18_GRANTS, "A", "B2"),
                    (12, "Which grant focuses on statistical methods to speed up trials for childhood cancer drugs?", R18_GRANTS, "D", "B2"),
                    (13, "Which award accepts physicians without a PhD if they have sufficient field experience?", R18_GRANTS, "B", "B2"),
                    (14, "Which grant relies on remote analysis of hospital genomic data via secure cloud computing?", R18_GRANTS, "C", "B2"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Smart Grid Load Balancing",
        (
            "I. Traditional power grids operated on a simple one-way logic: massive coal or gas turbines ramped "
            "up output whenever factories and households switched on appliances. Wind turbines and solar panels "
            "invert that model because their generation fluctuates with passing clouds and shifting weather "
            "fronts. When supply and demand fall out of sync by even a fraction of a second, grid frequency "
            "drifts from its 50-hertz target, risking blackouts.\n\n"
            "II. To anticipate these swings before they occur, grid operators now feed satellite cloud imagery, "
            "barometric pressure readings, and historical consumption logs into machine-learning models. By "
            "predicting a sudden drop in solar output twenty minutes ahead, control rooms can pre-warm standby "
            "hydropower turbines or schedule battery discharges smoothly.\n\n"
            "III. Rather than adjusting supply alone, smart grids increasingly recruit consumers to flex their "
            "demand. Through smart meters and time-of-use tariffs, electricity prices drop sharply at midday "
            "when solar panels peak and climb during evening dinner hours. Automated dishwashers, heat pumps, "
            "and commercial cold-storage warehouses automatically shift energy-hungry cycles to cheaper windows.\n\n"
            "IV. Parked electric vehicles represent another vast, untapped balancing resource. Because private "
            "cars sit idle over 90 percent of the day, bidirectional chargers allow fleets of plugged-in EVs "
            "to absorb surplus wind power at night and feed small bursts back into the local neighbourhood grid "
            "during brief evening spikes—earning owners credits without draining their morning commute range.\n\n"
            "V. Geography also helps smooth renewable intermittency. High-voltage direct-current (HVDC) "
            "interconnectors link regions with complementary weather patterns—for example, transmitting excess "
            "North Sea offshore wind power to alpine pumped-hydro reservoirs in Norway or sunny southern grids "
            "when northern skies turn still.\n\n"
            "VI. Yet digitising every substation, smart meter, and home charger widens the grid's attack surface. "
            "Cybersecurity specialists warn that compromised Internet-of-Things thermostats or charging networks "
            "could theoretically be commanded simultaneously to switch on or off, creating artificial demand "
            "surges designed to trip regional transformers."
        ),
        [
            (
                "heading",
                "Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.",
                [
                    (15, "Choose the most suitable heading for Paragraph I.", R18_HEADINGS, "C", "B1"),
                    (16, "Choose the most suitable heading for Paragraph II.", R18_HEADINGS, "H", "B2"),
                    (17, "Choose the most suitable heading for Paragraph III.", R18_HEADINGS, "D", "B1"),
                    (18, "Choose the most suitable heading for Paragraph IV.", R18_HEADINGS, "A", "B2"),
                    (19, "Choose the most suitable heading for Paragraph V.", R18_HEADINGS, "F", "B2"),
                    (20, "Choose the most suitable heading for Paragraph VI.", R18_HEADINGS, "G", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Procrastination & Perfectionism",
        (
            "For decades, popular self-help books treated chronic procrastination as a simple failure of time "
            "management—easily cured by colour-coded planners or stricter to-do lists. Psychological research "
            "over the past twenty years tells a very different story. According to studies led by Tim Pychyl "
            "and Fuschia Sirois, procrastination is fundamentally an emotion-regulation problem: we delay tasks "
            "not because we cannot calculate deadlines, but because we want to escape the unpleasant feelings "
            "—boredom, self-doubt, or anxiety—that a specific task triggers.\n\n"
            "This emotional model explains why perfectionism and procrastination so often travel together. "
            "Perfectionists frequently equate their self-worth with flawless performance, turning an ordinary "
            "essay or presentation into a high-stakes verdict on their competence. Fearing that their best "
            "effort might still fall short of impossible internal standards, they postpone starting altogether. "
            "Paradoxically, delaying until the last minute offers a psychological shield: if the rushed result "
            "is mediocre, they can blame lack of time rather than lack of ability.\n\n"
            "Fortunately, interventions targeting emotional avoidance prove far more effective than guilt-inducing "
            "schedules. Experiments show that students who practise self-compassion—acknowledging frustration "
            "without harsh self-criticism—are significantly less likely to procrastinate on subsequent exams. "
            "Equally helpful is shrinking the initial barrier: committing to just five minutes of imperfect "
            "drafting lowers the emotional threat enough for action to begin, after which motivation often follows."
        ),
        [
            (
                "mcq",
                "Choose the correct answer based on the text.",
                [
                    (
                        21,
                        "According to Pychyl and Sirois, what is the primary root of chronic procrastination?",
                        abc(
                            "Inability to estimate how many hours a project will take.",
                            "Desire to avoid negative emotions associated with a task.",
                            "Lack of access to digital calendars and planning apps.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "Why do perfectionists sometimes delay starting a project until the last moment?",
                        abc(
                            "So they can attribute any disappointing outcome to time pressure rather than ability.",
                            "Because they believe rushed work always receives higher grades.",
                            "Because they prefer working late at night when libraries are quiet.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        23,
                        "What did experiments reveal about students who practised self-compassion?",
                        abc(
                            "They stopped caring about exam scores altogether.",
                            "They showed lower rates of procrastination on later tests.",
                            "They needed twice as much time to complete simple assignments.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        24,
                        "Why does the author recommend committing to five minutes of imperfect drafting?",
                        abc(
                            "It reduces the emotional fear of starting, allowing momentum to build.",
                            "It guarantees the final essay will require no further editing.",
                            "It trains students to memorise facts twice as quickly.",
                        ),
                        "a",
                        "B2",
                    ),
                ],
            ),
            (
                "tfng",
                "Do the statements agree with the information in the text? True, False or Not Given.",
                [
                    (25, "Traditional self-help advice mostly viewed procrastination as a scheduling issue.", TFNG, "true", "B2"),
                    (26, "Perfectionists rarely care whether others judge their competence.", TFNG, "false", "B2"),
                    (27, "Fuschia Sirois conducted her earliest procrastination studies in Canadian high schools.", TFNG, "ng", "B2"),
                    (28, "Harsh self-criticism is more effective than self-compassion at stopping procrastination.", TFNG, "false", "B2"),
                    (29, "Motivation frequently increases once a person gets past the initial few minutes of a task.", TFNG, "true", "B2"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Future of Nuclear Fusion",
        (
            "Unlike conventional nuclear fission reactors, which split heavy uranium atoms and generate long-lived "
            "radioactive waste, nuclear fusion powers the Sun by forcing light hydrogen isotopes—deuterium and "
            "tritium—to merge into helium, releasing vast energy with minimal long-term waste and zero carbon "
            "emissions. Yet replicating stellar conditions on Earth requires heating plasma to over 100 million "
            "degrees Celsius—hotter than the solar core—while confining it away from reactor walls using "
            "immense superconducting magnets or synchronised laser pulses.\n\n"
            "Recent milestones have rekindled optimism after decades of missed deadlines. In 2022, researchers "
            "at the US National Ignition Facility achieved 'scientific breakeven' for the first time, firing "
            "192 lasers at a peppercorn-sized fuel pellet to produce more fusion energy than the laser light "
            "delivered to the target. Meanwhile, private start-ups are deploying high-temperature superconducting "
            "magnets that allow compact, cheaper tokamak reactors rather than multi-decade megaprojects like "
            "ITER in southern France.\n\n"
            "Even so, commercial fusion electricity remains years away because laboratory breakeven ignores "
            "the huge energy required to power lasers, cool magnets, and run steam turbines. Furthermore, "
            "engineers must solve a critical materials bottleneck: tritium is exceedingly rare in nature and "
            "must be 'bred' inside the reactor using lithium blankets, while intense neutron bombardment "
            "gradually weakens structural steel walls. Consequently, energy analysts view fusion not as a "
            "substitute for wind, solar, and batteries this decade, but as a potential mid-century firm "
            "power source for heavy industry."
        ),
        [
            (
                "mcq",
                "Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "How does nuclear fusion differ from conventional nuclear fission?",
                        abc(
                            "Fusion splits heavy uranium atoms at room temperature.",
                            "Fusion combines light hydrogen isotopes and produces far less long-lived waste.",
                            "Fusion requires burning fossil fuels to start the magnetic reaction.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "What milestone was achieved at the US National Ignition Facility in 2022?",
                        abc(
                            "A fusion pellet generated more energy than the laser light hitting it.",
                            "A compact tokamak supplied electricity to a Californian city.",
                            "Engineers eliminated the need for cooling systems in laser reactors.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        32,
                        "Why are private fusion companies adopting high-temperature superconducting magnets?",
                        abc(
                            "They allow reactors to be built smaller and more affordably than giant international projects.",
                            "They operate without requiring any electricity or hydrogen fuel.",
                            "They completely stop neutrons from hitting the reactor's steel walls.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        33,
                        "Why does the author say 'scientific breakeven' does not yet mean commercial power?",
                        abc(
                            "The calculation excludes the massive electricity needed to run lasers and plant systems.",
                            "Helium gas produced by fusion cannot be vented safely into the air.",
                            "Laser targets can only be manufactured once every ten years.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        34,
                        "What supply challenge is associated with tritium fuel?",
                        abc(
                            "Tritium is scarce naturally and must be manufactured inside the reactor using lithium.",
                            "Tritium can only be mined from deep ocean trenches near France.",
                            "Tritium freezes at room temperature and blocks superconducting magnets.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        35,
                        "What role do energy analysts foresee for fusion in the coming decades?",
                        abc(
                            "Replacing all solar and wind installations within the next five years.",
                            "Serving later this century as steady power alongside today's renewables.",
                            "Powering passenger aircraft once lithium batteries are phased out.",
                        ),
                        "b",
                        "B2",
                    ),
                ],
            )
        ],
    ),
]


# ==============================================================================
# READING MOCK 19
# ==============================================================================

R19_CAMPS = [
    ["A", "A — Carpathian Watershed & Forestry Youth Camp (Romania)"],
    ["B", "B — Coral Reef Resilience & Diving Academy (Fiji)"],
    ["C", "C — Urban Circular Economy & Policy Bootcamp (Copenhagen)"],
    ["D", "D — Patagonian Glacier & Climate Storytelling Lab (Argentina)"],
]

R19_HEADINGS = [
    ["A", "A. How pyrolysis turns crop waste into stable carbon charcoal"],
    ["B", "B. Why biochar's porous structure retains water and nutrients"],
    ["C", "C. Ancient Amazonian 'terra preta' soils that inspired modern research"],
    ["D", "D. Why biochar completely eliminates the need for rainfall in deserts"],
    ["E", "E. Risks of heavy-metal contamination from poorly sourced feedstocks"],
    ["F", "F. Locking carbon underground for centuries while cutting methane"],
    ["G", "G. High transport costs and competition for biomass residues"],
    ["H", "H. How earthworms destroy biochar particles within two seasons"],
]

READING_MOCK_19_PARTS = [
    (
        1,
        "Part 1: Karshi Ancient Caravanserai",
        (
            "Standing along a historic branch of the Silk Road in southern Uzbekistan, the medieval "
            "caravanserai of Karshi once offered weary merchants a fortified haven between Bukhara and "
            "Samarkand. Built from kiln-fired bricks in the sixteenth century, the rectangular complex "
            "featured a single heavy wooden gate that was bolted at dusk to protect silk, spices, and silver "
            "from desert bandits. Inside, vaulted brick alcoves surrounded a wide central courtyard where "
            "traders unloaded goods and watered their camels at a shaded cistern.\n\n"
            "While lower rooms served as stables and storerooms, upper-storey chambers provided simple "
            "sleeping quarters heated by clay braziers during chilly steppe winters. Archaeologists excavating "
            "the courtyard have uncovered Chinese porcelain shards, brass weights, and copper coins minted "
            "across three empires—vivid proof of Karshi's cosmopolitan reach. Following careful structural "
            "conservation, the restored caravanserai now houses an artisan bazaar where visitors can watch "
            "weavers craft vibrant suzani embroidery."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "The sixteenth-century caravanserai in Karshi was constructed using kiln-fired ___.", None, "bricks", "A2"),
                    (2, "Its single wooden gate was locked every night to keep out desert ___.", None, "bandits", "B1"),
                    (3, "Merchants watered their camels at a shaded ___ in the middle of the courtyard.", None, "cistern", "B1"),
                    (4, "Upstairs bedrooms were warmed in winter using small clay ___.", None, "braziers", "B1"),
                    (5, "Excavations revealed foreign coins, brass weights, and pieces of Chinese ___.", None, "porcelain", "B1"),
                    (6, "Today the restored monument hosts local artisans producing colourful suzani ___.", None, "embroidery", "B1"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Environmental Leadership Camps",
        (
            "A — Carpathian Watershed & Forestry Youth Camp (Romania)\n"
            "Open to university students aged 18 to 24. Participants spend ten days mapping mountain streams, "
            "planting native beech saplings, and interviewing timber-town mayors. Accommodation is in shared "
            "wooden mountain huts with no Wi-Fi; hiking boots and waterproof jackets are mandatory. Full "
            "scholarships cover train travel from anywhere in Europe.\n\n"
            "B — Coral Reef Resilience & Diving Academy (Fiji)\n"
            "Combines marine biology seminars with daily reef-survey dives to monitor coral bleaching and "
            "sea-urchin populations. Applicants must already hold an Open Water scuba certification and pass "
            "a swim test on arrival. Campers earn an internationally recognised reef-monitoring certificate "
            "upon completing a group conservation proposal.\n\n"
            "C — Urban Circular Economy & Policy Bootcamp (Copenhagen)\n"
            "A five-day intensive workshop for young professionals and graduate students interested in zero-waste "
            "city planning. Teams tour district recycling plants by bicycle and pitch packaging-reduction "
            "policies to municipal councillors. No outdoor fieldwork is involved, and all sessions take place "
            "in English.\n\n"
            "D — Patagonian Glacier & Climate Storytelling Lab (Argentina)\n"
            "Pairs environmental journalists, photographers, and glaciology students to document retreating "
            "ice fields in southern Patagonia. Candidates submit a two-minute video pitch alongside their "
            "application. The camp provides crampons and satellite communicators, though participants must "
            "arrange their own medical evacuation insurance."
        ),
        [
            (
                "match",
                "Read the four camp descriptions (A-D) and match each question (7-14) to the correct camp.",
                [
                    (7, "Which camp requires applicants to submit a short video when applying?", R19_CAMPS, "D", "B1"),
                    (8, "Which programme is strictly for participants who already have a diving qualification?", R19_CAMPS, "B", "B1"),
                    (9, "Which camp takes place in a city and includes cycling tours of waste facilities?", R19_CAMPS, "C", "B1"),
                    (10, "Which camp houses participants in off-grid mountain cabins without internet access?", R19_CAMPS, "A", "B1"),
                    (11, "Which programme asks teams to present policy ideas directly to local government officials?", R19_CAMPS, "C", "B2"),
                    (12, "Which camp requires attendees to purchase their own emergency medical evacuation cover?", R19_CAMPS, "D", "B2"),
                    (13, "Which camp pays for European rail fares for successful scholarship applicants?", R19_CAMPS, "A", "B2"),
                    (14, "Which academy awards an official survey credential after a team conservation project?", R19_CAMPS, "B", "B2"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Biochar Soil Restoration",
        (
            "I. Deep within the Amazon basin, patches of remarkably fertile black soil—known locally as terra "
            "preta—stand in stark contrast to the pale, nutrient-poor clay surrounding them. Archaeologists "
            "discovered that pre-Columbian farmers created these dark earths centuries ago by blending cooking "
            "charcoal, bone fragments, and organic compost into their fields, preserving fertility long after "
            "settlements vanished.\n\n"
            "II. Inspired by those ancient plots, modern agronomists manufacture 'biochar' by heating forestry "
            "trimming, rice husks, or nutshells in an oxygen-starved kiln—a process called pyrolysis. Rather "
            "than burning to ash, the biomass transforms into a lightweight, carbon-rich charcoal while "
            "releasing synthetic gas that can power the kiln itself.\n\n"
            "III. Under a microscope, biochar resembles a honeycomb riddled with millions of tiny pores. When "
            "tilled into sandy or degraded farmland, these microscopic cavities act like sponges, holding "
            "moisture during dry spells and trapping dissolved nitrogen and potassium so rain does not wash "
            "fertilisers into nearby rivers. Beneficial soil fungi also colonise the pores, shielding plant "
            "roots from stress.\n\n"
            "IV. Beyond boosting harvests, biochar serves as a durable carbon sink. Whereas fallen leaves rot "
            "within months and return carbon dioxide to the atmosphere, biochar's molecular rings resist "
            "microbial decay for hundreds or even thousands of years. Turning agricultural residues into "
            "biochar rather than letting them decompose in wet piles also avoids potent methane emissions.\n\n"
            "V. Scaling biochar globally, however, is constrained by feedstock logistics and economics. Moving "
            "bulky crop waste long distances to central pyrolysis plants quickly erodes both profit margins "
            "and carbon savings, while bioenergy plants and livestock bedding suppliers often compete for the "
            "same straw and wood chips.\n\n"
            "VI. Quality control presents a further safeguard issue. If manufacturers pyrolyse painted "
            "demolition timber, sewage sludge, or plastic-laced waste, toxic heavy metals and polycyclic "
            "aromatic hydrocarbons can concentrate in the finished char. Strict certification standards are "
            "therefore essential to ensure farmers only apply clean, plant-based biochar to food crops."
        ),
        [
            (
                "heading",
                "Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.",
                [
                    (15, "Choose the most suitable heading for Paragraph I.", R19_HEADINGS, "C", "B1"),
                    (16, "Choose the most suitable heading for Paragraph II.", R19_HEADINGS, "A", "B1"),
                    (17, "Choose the most suitable heading for Paragraph III.", R19_HEADINGS, "B", "B2"),
                    (18, "Choose the most suitable heading for Paragraph IV.", R19_HEADINGS, "F", "B2"),
                    (19, "Choose the most suitable heading for Paragraph V.", R19_HEADINGS, "G", "B2"),
                    (20, "Choose the most suitable heading for Paragraph VI.", R19_HEADINGS, "E", "B2"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Attention Economy & Reading",
        (
            "In 1971, economist Herbert Simon famously observed that a wealth of information creates a poverty "
            "of attention. Half a century later, smartphone notifications, infinite-scroll feeds, and algorithmic "
            "video recommendations have turned human attention into the world's most fiercely contested "
            "commodity. Literacy researchers now ask whether habitual rapid skimming on screens is subtly "
            "reshaping how our brains process sustained written arguments.\n\n"
            "Reading researcher Maryanne Wolf distinguishes between 'deep reading'—the slow, reflective "
            "immersion that supports inference, empathy, and critical evaluation—and the F-shaped scanning "
            "pattern typical of web browsing, where eyes dart across headlines and keywords before jumping "
            "away. Crucially, Wolf argues that the brain's reading circuit is not genetically pre-wired like "
            "spoken language; it is plastic, continually adapting to the medium we use most.\n\n"
            "Empirical studies support this nuance. Meta-analyses comparing comprehension of informational "
            "texts on paper versus screens—covering more than 170,000 participants—found a consistent, modest "
            "advantage for print, particularly under time pressure. Readers on screens frequently overestimated "
            "how well they had understood a passage, a phenomenon psychologists call 'screen inferiority'. "
            "Rather than abandoning digital texts, educators increasingly advocate 'bi-literate' habits: using "
            "screens for rapid lookup while reserving quiet, notification-free blocks for print or distraction-free "
            "e-readers when tackling complex ideas."
        ),
        [
            (
                "mcq",
                "Choose the correct answer based on the text.",
                [
                    (
                        21,
                        "What point was Herbert Simon making in his 1971 observation?",
                        abc(
                            "Abundant information makes human attention increasingly scarce.",
                            "Printed books would disappear within fifty years.",
                            "People read faster when surrounded by noisy environments.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        22,
                        "According to Maryanne Wolf, how does the brain's reading circuit differ from spoken language?",
                        abc(
                            "Reading is genetically hardwired at birth while speech is not.",
                            "The reading network is adaptable and changes according to our reading habits.",
                            "Only children under ten can develop deep reading skills.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        23,
                        "What did meta-analyses of over 170,000 readers reveal about screen versus paper reading?",
                        abc(
                            "Screen readers consistently outperformed paper readers on timed tests.",
                            "Paper readers showed a modest comprehension advantage, especially under time limits.",
                            "There was zero measurable difference between paper and screen comprehension.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        24,
                        "What does the term 'screen inferiority' refer to in the final paragraph?",
                        abc(
                            "The low brightness of older computer monitors.",
                            "Readers on screens thinking they understood more than they actually did.",
                            "Software tools that automatically shorten academic articles.",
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
                    (25, "Web browsing often encourages an F-shaped eye-movement pattern focused on keywords.", TFNG, "true", "B2"),
                    (26, "Deep reading requires slow reflection and supports critical analysis.", TFNG, "true", "B2"),
                    (27, "Maryanne Wolf recommends banning smartphones for all university students.", TFNG, "false", "B2"),
                    (28, "E-readers were invented specifically to cure screen inferiority in 2010.", TFNG, "ng", "B2"),
                    (29, "Educators suggest combining digital search skills with distraction-free reading for complex texts.", TFNG, "true", "B2"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Urban Micro-Mobility",
        (
            "Over the past decade, dockless electric scooters and shared e-bikes have proliferated across "
            "hundreds of cities, promising a nimble solution to the 'first-and-last-mile' gap that leaves "
            "commuters reluctant to walk twenty minutes to a metro station. Supporters contend that lightweight "
            "electric vehicles—weighing under twenty-five kilograms—can replace short car journeys, ease "
            "downtown congestion, and cut tailpipe emissions without waiting years for new rail lines.\n\n"
            "Real-world transport audits, however, paint a far more mixed picture. Surveys in Paris, Zurich, "
            "and Portland revealed that a majority of shared e-scooter trips actually replaced walking, cycling, "
            "or public buses rather than private cars. When battery manufacturing, daily van collection for "
            "recharging, and short vehicle lifespans of early scooter fleets were factored in, several early "
            "life-cycle studies found higher net carbon emissions per passenger-kilometre than riding a diesel "
            "bus.\n\n"
            "In response, city authorities have moved from chaotic laissez-faire rollouts toward strict "
            "regulation. Municipalities now cap fleet numbers, mandate swappable batteries that operators "
            "collect by cargo bike, and use GPS geofencing to automatically slow scooters in pedestrian plazas "
            "or prohibit parking on narrow pavements. Crucially, urban planners emphasise that micro-mobility "
            "only fulfils its environmental promise when paired with protected bike lanes—allowing riders to "
            "travel safely off sidewalks—and integrated ticketing with trains and buses so cars genuinely stay "
            "parked at home."
        ),
        [
            (
                "mcq",
                "Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "What urban transport problem were shared e-scooters and e-bikes expected to solve?",
                        abc(
                            "Long-distance freight delivery between industrial ports.",
                            "The short gap between commuters' homes and public transit stations.",
                            "Lack of underground parking garages in suburban shopping malls.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "What did transport surveys in Paris, Zurich, and Portland discover about e-scooter riders?",
                        abc(
                            "Most riders would otherwise have walked, cycled, or taken a bus.",
                            "Almost 90 percent of riders sold their private cars within a year.",
                            "Scooters were used exclusively by tourists on weekends.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        32,
                        "Why did early life-cycle studies show surprisingly high emissions for shared scooters?",
                        abc(
                            "Scooters burn petrol whenever they climb steep hills.",
                            "Short hardware lifespans and diesel vans collecting scooters for charging added emissions.",
                            "Charging stations drew power exclusively from coal-fired ships.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        33,
                        "How are cities using GPS geofencing to manage shared scooters?",
                        abc(
                            "To automatically reduce speed in pedestrian zones and restrict pavement parking.",
                            "To track individual commuters' home addresses for tax purposes.",
                            "To disconnect scooters from mobile apps after midnight.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        34,
                        "According to urban planners, what infrastructure is essential for micro-mobility to succeed?",
                        abc(
                            "Wider motorway lanes and multi-storey car parks.",
                            "Protected bike lanes and unified ticketing with public transit.",
                            "Free charging docks inside every private apartment building.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        35,
                        "What is the main conclusion of the passage?",
                        abc(
                            "Micro-mobility should be banned permanently from all city centres.",
                            "Shared e-scooters and e-bikes deliver real benefits only under smart regulation and safe infrastructure.",
                            "Swappable batteries have made public buses completely obsolete.",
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
# READING MOCK 20
# ==============================================================================

R20_ACCELERATORS = [
    ["A", "A — Nordic CleanTech Foundry (Stockholm)"],
    ["B", "B — MedTech Regulatory Bridge (Boston)"],
    ["C", "C — Silk Road AgriTech Venture Studio (Tashkent)"],
    ["D", "D — Open-Source AI & Compute Incubator (Toronto)"],
]

R20_HEADINGS = [
    ["A", "A. Why lead toxicity and moisture sensitivity hinder commercial warranties"],
    ["B", "B. Historical discovery of natural perovskite crystals in the Ural Mountains"],
    ["C", "C. Stacking perovskite over silicon to break single-junction efficiency limits"],
    ["D", "D. Lightweight, flexible films printed onto curved roofs and vehicles"],
    ["E", "E. How low-temperature solution printing slashes factory energy use"],
    ["F", "F. Why perovskite cells can only operate in sub-zero polar climates"],
    ["G", "G. Replacing rare-earth wind turbines with perovskite batteries"],
    ["H", "H. Sealing cells with glass barriers and recycling lead components"],
]

READING_MOCK_20_PARTS = [
    (
        1,
        "Part 1: Nukus Savitsky Museum",
        (
            "In the remote desert city of Nukus in northwestern Uzbekistan stands one of the world's most "
            "unlikely art collections. Known officially as the Karakalpakstan State Museum of Art, it was "
            "founded in 1966 by Igor Savitsky, a Moscow-born painter and archaeologist who arrived in the "
            "Aral Sea region to document traditional carpets and silver jewellery. Before long, Savitsky "
            "began quietly rescuing thousands of avant-garde paintings that Soviet censors had banned from "
            "public display in Moscow and Leningrad.\n\n"
            "Because Nukus lay far beyond the gaze of central authorities, Savitsky could store bold "
            "modernist canvases safely in humble mud-brick storerooms, persuading local officials to buy "
            "them on modest municipal budgets. Today, the museum safeguards over ninety thousand artefacts, "
            "ranging from ancient Zoroastrian ossuaries and Karakalpak folk embroidery to vibrant modernist "
            "portraits. Climate-controlled galleries now protect these fragile works from extreme desert "
            "heat and blowing dust, drawing curators and art lovers across the Kyzylkum Desert."
        ),
        [
            (
                "gap_fill",
                "Read the passage and complete each sentence (1-6) with ONE WORD from the text.",
                [
                    (1, "Igor Savitsky originally travelled to Nukus to record silver jewellery and traditional ___.", None, "carpets", "A2"),
                    (2, "He secretly collected avant-garde artworks that had been ___ by Soviet censors.", None, "banned", "B1"),
                    (3, "Because Nukus was so isolated, Savitsky stored paintings safely in ___ storerooms.", None, "mud-brick", "B1"),
                    (4, "The museum's collection holds more than ninety thousand cultural ___.", None, "artefacts", "B1"),
                    (5, "Modern galleries use climate control to shield artworks from desert heat and ___.", None, "dust", "A2"),
                    (6, "Today, visitors cross the Kyzylkum ___ to see the extraordinary collection.", None, "Desert", "A2"),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Startup Accelerators",
        (
            "A — Nordic CleanTech Foundry (Stockholm)\n"
            "Accepts hardware startups developing battery recycling, green steel, or industrial heat pumps. "
            "Teams receive EUR 120,000 in non-dilutive grant capital—meaning the foundry takes zero equity—plus "
            "six months of access to a high-voltage testing workshop. Founders must relocate at least two "
            "co-founders to Stockholm for the duration of the cohort.\n\n"
            "B — MedTech Regulatory Bridge (Boston)\n"
            "Tailored for medical device and diagnostic founders preparing clinical safety dossiers for US FDA "
            "approval. Rather than offering seed cash, the programme pairs each startup with former hospital "
            "chief medical officers and regulatory lawyers. Applicants must already possess a working prototype "
            "tested in a university or hospital lab.\n\n"
            "C — Silk Road AgriTech Venture Studio (Tashkent)\n"
            "Supports Central Asian founders building drip-irrigation sensors, drone crop mapping, and cold-chain "
            "logistics. Teams pitch in Russian, Uzbek, or English and receive pilot plots on partner farms in "
            "Samarkand and Fergana. A 5 percent equity stake is exchanged for USD 50,000 in seed funding and "
            "legal incorporation support.\n\n"
            "D — Open-Source AI & Compute Incubator (Toronto)\n"
            "Designed for solo researchers and small teams releasing open-weight machine-learning tools for "
            "climate modelling or low-resource languages. Participants receive USD 100,000 worth of cloud GPU "
            "credits and work entirely remotely. All model weights and training scripts created during the "
            "programme must be released under an open-source licence."
        ),
        [
            (
                "match",
                "Read the four accelerator descriptions (A-D) and match each question (7-14) to the correct accelerator.",
                [
                    (7, "Which accelerator provides funding without taking any ownership stake in the startup?", R20_ACCELERATORS, "A", "B1"),
                    (8, "Which programme gives startups cloud computing credits rather than requiring relocation?", R20_ACCELERATORS, "D", "B1"),
                    (9, "Which accelerator focuses on helping device makers navigate US medical approval rules?", R20_ACCELERATORS, "B", "B1"),
                    (10, "Which studio offers real farmland test sites in Uzbekistan for agricultural startups?", R20_ACCELERATORS, "C", "B1"),
                    (11, "Which programme requires applicants to have already built and lab-tested a prototype?", R20_ACCELERATORS, "B", "B2"),
                    (12, "Which accelerator requires founders to publish their code and models under an open licence?", R20_ACCELERATORS, "D", "B2"),
                    (13, "Which programme takes a 5 percent equity share in exchange for seed capital?", R20_ACCELERATORS, "C", "B2"),
                    (14, "Which accelerator asks at least two founders to move to Sweden during the six-month cohort?", R20_ACCELERATORS, "A", "B2"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Perovskite Solar Cells",
        (
            "I. Conventional silicon solar panels dominate global rooftops, yet refining ultra-pure silicon wafers "
            "requires furnaces heated above 1,400°C. Perovskite solar cells—named after a crystal lattice "
            "structure—can be dissolved into liquid inks and printed at room or mild temperatures using roll-to-roll "
            "machines similar to newspaper presses, drastically cutting manufacturing energy and factory costs.\n\n"
            "II. Because perovskite absorber layers are roughly a thousand times thinner than silicon wafers, "
            "they can be coated onto bendable plastic foils or curved glass. Engineers envision lightweight "
            "solar skins wrapping warehouse roofs too weak for heavy glass panels, powering delivery vans, or "
            "supplying portable electricity for disaster-relief tents.\n\n"
            "III. Even more exciting for utility-scale grids are 'tandem' cells that layer a semi-transparent "
            "perovskite film directly atop a traditional silicon cell. While perovskite captures high-energy "
            "blue photons, the underlying silicon harvests red and infrared light—pushing laboratory conversion "
            "efficiency past 33 percent, well beyond silicon's theoretical single-layer ceiling.\n\n"
            "IV. Despite these records, commercial rollout has stalled over durability. Early perovskite films "
            "degraded within months when exposed to humidity, ultraviolet rays, or thermal cycling—far short "
            "of the twenty-five-year warranties buyers expect from silicon. Furthermore, the highest-performing "
            "formulations contain trace amounts of water-soluble lead, raising environmental concerns if a "
            "panel cracks in hail.\n\n"
            "V. Materials chemists are tackling both weaknesses simultaneously. By sandwiching perovskite layers "
            "between impermeable glass-polymer barriers and adding self-healing molecular additives, prototype "
            "modules now survive thousands of hours in damp-heat chambers. Meanwhile, lead-absorbing resin "
            "coatings and closed-loop recycling protocols aim to capture heavy metals safely at end of life.\n\n"
            "VI. Yet the crystal's journey actually began in geology, not electronics. The mineral calcium "
            "titanium oxide was first unearthed in Russia's Ural Mountains in 1839 and named after mineralogist "
            "Lev Perovski; only in 2009 did Japanese researchers demonstrate that synthetic halide versions "
            "could convert sunlight into electricity."
        ),
        [
            (
                "heading",
                "Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.",
                [
                    (15, "Choose the most suitable heading for Paragraph I.", R20_HEADINGS, "E", "B2"),
                    (16, "Choose the most suitable heading for Paragraph II.", R20_HEADINGS, "D", "B1"),
                    (17, "Choose the most suitable heading for Paragraph III.", R20_HEADINGS, "C", "B2"),
                    (18, "Choose the most suitable heading for Paragraph IV.", R20_HEADINGS, "A", "B2"),
                    (19, "Choose the most suitable heading for Paragraph V.", R20_HEADINGS, "H", "B2"),
                    (20, "Choose the most suitable heading for Paragraph VI.", R20_HEADINGS, "B", "B1"),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Creativity & Daydreaming",
        (
            "In our hyper-scheduled workplaces, daydreaming is routinely dismissed as idle distraction. Yet "
            "cognitive neuroscientists have uncovered a striking paradox: when we step away from focused "
            "problem-solving to wash dishes or stroll without headphones, the brain does not power down. "
            "Instead, it shifts into the 'default mode network' (DMN)—a constellation of regions linking the "
            "medial prefrontal cortex, posterior cingulate cortex, and hippocampus.\n\n"
            "During mind-wandering, the DMN quietly replays recent experiences and combines distant memories "
            "into novel associations. Classic psychological experiments by Jonathan Schooler and Benjamin Baird "
            "demonstrated this 'incubation effect'. Participants asked to list unusual uses for everyday objects "
            "first tackled the task, then took a twelve-minute break. Those given an undemanding visual task "
            "that allowed gentle daydreaming generated 41 percent more creative solutions afterward than peers "
            "who either worked continuously or performed a demanding memory test.\n\n"
            "However, creativity researchers stress that unstructured daydreaming alone rarely produces "
            "breakthroughs. Productive insight depends on an interplay between the DMN—which generates raw, "
            "unfiltered ideas—and the executive control network, which later evaluates, refines, and discards "
            "unworkable concepts. Similarly, anxious rumination over unpaid bills hijacks the DMN without "
            "sparking originality; only curious, low-stakes mind-wandering after thorough preparation reliably "
            "unlocks fresh connections."
        ),
        [
            (
                "mcq",
                "Choose the correct answer based on the text.",
                [
                    (
                        21,
                        "What happens in the brain when a person performs a simple, routine activity like washing dishes?",
                        abc(
                            "Neural activity drops to near zero until focused work resumes.",
                            "The brain activates the default mode network to link memories and experiences.",
                            "The hippocampus shuts down to conserve glucose for later tasks.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        22,
                        "In Baird and Schooler's experiment, which group produced the highest increase in creative ideas?",
                        abc(
                            "Participants who worked nonstop without any break.",
                            "Participants who completed a tough memory test during their break.",
                            "Participants who did an easy visual task that permitted daydreaming.",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        23,
                        "What role does the executive control network play in the creative process?",
                        abc(
                            "It judges and refines the raw ideas generated during daydreaming.",
                            "It prevents the hippocampus from replaying recent memories.",
                            "It replaces the default mode network in professional artists.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        24,
                        "Why does anxious worrying fail to produce creative insights according to the final paragraph?",
                        abc(
                            "Worry completely deactivates the default mode network.",
                            "Ruminating over stress occupies the network without fostering playful exploration.",
                            "Only people with musical training can benefit from mind-wandering.",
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
                    (25, "Modern workplaces generally encourage employees to spend long hours daydreaming.", TFNG, "false", "B2"),
                    (26, "In the incubation experiment, the break lasted twelve minutes.", TFNG, "true", "B2"),
                    (27, "Listening to podcasts while walking boosts default mode network activity.", TFNG, "ng", "B2"),
                    (28, "Creative breakthroughs usually require both idea generation and critical evaluation.", TFNG, "true", "B2"),
                    (29, "Preparation beforehand makes subsequent daydreaming more likely to yield useful ideas.", TFNG, "true", "C1"),
                ],
            ),
        ],
    ),
    (
        5,
        "Part 5: Global Water Scarcity Governance",
        (
            "Although freshwater covers a small fraction of Earth's surface, hydrologists emphasise that global "
            "water scarcity is rarely caused by an absolute shortage of molecules; rather, it is a crisis of "
            "allocation, infrastructure, and governance. Agriculture alone accounts for roughly 70 percent of "
            "global freshwater withdrawals, yet in many arid river basins, outdated open-channel irrigation "
            "loses up to half its water to evaporation and seepage before reaching crop roots. Meanwhile, "
            "ageing municipal pipes in major cities routinely leak a third of their treated supply.\n\n"
            "Reforming how water is governed proves far harder than building concrete dams. Because water "
            "has long been treated as a free public good, underpricing encourages wasteful flood irrigation "
            "of water-intensive crops like alfalfa or rice in desert regions. Yet raising water tariffs "
            "without safeguards risks pricing out low-income households and smallholder farmers. Progressive "
            "pricing models—which guarantee a free or heavily subsidised basic allowance for domestic drinking "
            "and sanitation while charging steeply for excessive industrial or luxury use—offer one promising "
            "compromise.\n\n"
            "Equally urgent is transboundary cooperation. More than 260 river basins cross international "
            "borders, meaning upstream dams or aquifer pumping directly alter downstream livelihoods. Where "
            "treaties rely on rigid fixed-volume quotas, prolonged droughts spark bitter diplomatic standoffs. "
            "Modern basin commissions—such as joint data-sharing platforms on the Mekong or Rhine—are "
            "replacing static quotas with proportional sharing rules and real-time satellite monitoring, "
            "recognising that sustainable water security depends as much on transparent institutions as on "
            "desalination plants."
        ),
        [
            (
                "mcq",
                "Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.",
                [
                    (
                        30,
                        "According to hydrologists, what is the primary driver of global water scarcity?",
                        abc(
                            "A permanent physical disappearance of water molecules from Earth.",
                            "Poor management, inefficient infrastructure, and flawed allocation systems.",
                            "Excessive drinking-water consumption by private households in cities.",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        31,
                        "What inefficiency is highlighted in the first paragraph regarding agriculture and cities?",
                        abc(
                            "Open irrigation canals and leaking urban pipes waste vast amounts of water.",
                            "Farmers refuse to grow crops near rivers due to high taxes.",
                            "Desalination plants consume 70 percent of global freshwater supplies.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        32,
                        "Why are governments hesitant to simply raise water prices across the board?",
                        abc(
                            "Higher tariffs could make essential water unaffordable for poor families and small farmers.",
                            "Rice and alfalfa automatically die if water is metered.",
                            "International treaties forbid charging industries for water use.",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        33,
                        "How do progressive water-pricing models address both equity and conservation?",
                        abc(
                            "By banning all agricultural irrigation during summer months.",
                            "By keeping basic household water cheap while charging much more for heavy use.",
                            "By giving every citizen an identical flat monthly bill regardless of volume.",
                        ),
                        "b",
                        "C1",
                    ),
                    (
                        34,
                        "Why do fixed-volume water treaties often fail during severe droughts?",
                        abc(
                            "They cannot adapt flexibly when total river flow drops sharply.",
                            "They prohibit upstream nations from collecting rainfall data.",
                            "They require rivers to be diverted into underground aquifers.",
                        ),
                        "a",
                        "C1",
                    ),
                    (
                        35,
                        "What does the author conclude is essential for long-term water security?",
                        abc(
                            "Building larger concrete dams on every major transboundary river.",
                            "Transparent governance and data-sharing alongside technical solutions.",
                            "Replacing all freshwater agriculture with ocean desalination.",
                        ),
                        "b",
                        "C1",
                    ),
                ],
            )
        ],
    ),
]
