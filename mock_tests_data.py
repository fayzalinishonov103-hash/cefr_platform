"""Full CEFR Multilevel Mock Tests Bank for Reading and Listening, plus Writing and Speaking Prompts.
All tests follow the exact Cambridge / DTM Multilevel format:
- Reading: 5 parts, 35 questions (60 min)
- Listening: 4 parts, 35 questions (35 min)
"""

# Helper for ABC options
def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]

TFNG = [["true", "True"], ["false", "False"], ["ng", "Not Given"]]


# ==============================================================================
# READING MOCK TEST 3 (CEFR Multilevel - 35 Questions)
# ==============================================================================
R3_P1 = """Ulugh Beg Observatory is situated on the hills of Samarkand, Uzbekistan. Built in the 1420s by the Timurid astronomer and ruler Ulugh Beg, it was considered by scholars to be one of the finest observatories in the Islamic world.

The centerpiece of the building was a gigantic meridian arc, known as the Fakhri sextant, which was carved directly into the limestone trench of the hill. The instrument had a radius of about forty meters, making it the largest curved measuring tool constructed up to that era. With this immense arc, astronomers could track the precise transit of the sun, moon, and distant celestial bodies with extraordinary accuracy.

In 1437, Ulugh Beg and his team completed the Zij-i Sultani, a comprehensive star catalog recording the exact coordinates of one thousand and eighteen stars. Amazingly, his calculation of the Earth's axial tilt differed by only a fraction of a degree from modern computerized measurements. Today, visitors from across the globe explore the surviving subterranean portion of the sextant and the adjacent historical museum."""

R3_P2 = """A. Global Innovation Fellowship. A twelve-month research grant open to doctoral scholars in renewable energy and green technologies. Fellows receive a monthly stipend of 3,500 euros, comprehensive health coverage, and access to state-of-the-art laboratory facilities in Munich. Applications close on March 15th.

B. Horizon Humanities Grant. Designed for early-career historians and archaeologists exploring Central Asian Silk Road heritage. Offers funding of up to 25,000 dollars for archival field research, travel expenses, and high-resolution digital scanning equipment. A completed manuscript or peer-reviewed publication is expected within two years.

C. Future Founders Venture Grant. Tailored for software engineers and aspiring entrepreneurs developing educational technology solutions. Provides seed funding of 50,000 dollars, six months of free co-working space in Singapore, and weekly mentorship sessions from venture capital investors. No academic degree is required to apply.

D. International Climate Action Residency. A six-month fully funded residency based in Stockholm for environmental journalists and documentary filmmakers. Participants receive housing, production equipment, and guaranteed media distribution across international broadcast networks. Applicants must submit a portfolio of published investigative work."""

R3_P3 = """I. Coral reefs occupy less than zero point two percent of the ocean floor, yet they harbor more than twenty-five percent of all marine species. These complex underwater ecosystems provide vital coastal defense against severe tropical storms, generate billions in eco-tourism, and sustain global fisheries that feed coastal communities.

II. Over the last four decades, rising sea surface temperatures caused by atmospheric greenhouse gas emissions have triggered unprecedented global coral bleaching events. When marine temperatures exceed normal seasonal thresholds by merely one degree Celsius for sustained periods, corals expel the symbiotic algae residing in their tissues, losing their vibrant color and essential nutrient supply.

III. Without these microscopic algae, corals begin to starve and become vulnerable to fatal microbial diseases. Even if water temperatures cool down in time for partial survival, the reproductive capacity of affected reefs is severely diminished for several successive breeding cycles.

IV. In addition to thermal stress, the absorption of excess atmospheric carbon dioxide is altering ocean chemistry, a process termed ocean acidification. As seawater pH declines, carbonate ions become scarce, making it exceptionally difficult for calcifying organisms to build and maintain their calcium carbonate skeletons.

V. In response to this catastrophic ecological decline, marine biologists are deploying innovative selective breeding techniques to cultivate 'super corals' that demonstrate natural genetic tolerance to higher temperatures and elevated acidity. These resilient strains are propagated in land-based nurseries before being transplanted onto degraded reef substrates.

VI. Nevertheless, conservation scientists emphasize that active biological restoration is merely a temporary band-aid. Without aggressive, binding global reductions in fossil fuel consumption, localized reef restoration efforts will inevitably be overwhelmed by accelerating climate change."""

R3_P4 = """For much of the twentieth century, conventional wisdom in educational psychology suggested that raising children bilingually caused cognitive confusion and delayed linguistic development. Parents who spoke minority languages were frequently advised by pediatricians to prioritize the dominant societal language at home. Modern cognitive neuroscience, however, has thoroughly overturned this misconception, revealing that mastering two or more linguistic codes confers profound, lifelong neurological advantages.

Using functional magnetic resonance imaging (fMRI), neuroscientists at the University of Edinburgh compared the neural architecture of lifelong bilingual individuals with monolinguals. The scans revealed that bilingual brains exhibit significantly denser gray matter volume in the anterior cingulate cortex and dorsolateral prefrontal cortex—regions responsible for the brain's executive control network. This network governs selective attention, cognitive flexibility, and task switching.

Because a bilingual speaker's active languages are simultaneously engaged in the mind, the brain must continually suppress the irrelevant vocabulary while retrieving the targeted language. This perpetual cognitive workout strengthens inhibitory control mechanisms. Consequently, bilingual adults consistently outperform monolinguals on complex problem-solving tasks that require ignoring irrelevant distractions. Furthermore, extensive epidemiological research indicates that bilingualism builds cognitive reserve, delaying the symptomatic onset of Alzheimer's disease and other forms of dementia by an average of four to five years."""

R3_P5 = """In contemporary industrialized societies, individuals are confronted with an unprecedented deluge of daily choices. From selecting among dozens of breakfast cereals in supermarkets to choosing investment portfolios or streaming entertainment options, modern culture treats personal choice as the supreme indicator of freedom and autonomy. However, an influential body of research spearheaded by social psychologist Barry Schwartz suggests that beyond a moderate threshold, the proliferation of options produces detrimental psychological consequences—a phenomenon termed 'the paradox of choice'.

When confronted with an excessive number of alternatives, decision-makers experience acute cognitive paralysis. Rather than empowering the consumer, vast arrays of options raise the cognitive effort required to evaluate competing attributes. Frequently, people respond by abandoning the decision entirely, sticking with default configurations, or postponing essential financial investments such as retirement savings. 

Moreover, even when consumers successfully make a purchase from an expansive menu, their post-decisional satisfaction is measurably lower than that of individuals who choose from a constrained set. Psychologists explain this through the concept of opportunity costs. Each option possesses attractive features; by selecting one product, the buyer is keenly aware of the appealing virtues forfeited from the rejected alternatives. This psychological friction generates counterfactual thinking and persistent regret, leaving the consumer perpetually wondering whether a superior outcome was missed.

To mitigate this burden, behavioral economists advocate for 'choice architecture' that intelligently curates options, provides transparent default settings, and eliminates superfluous variety. Ultimately, recognizing the cognitive limitations of the human mind allows institutions to design environments where decision-making fosters genuine wellbeing rather than exhaustion."""


# Options for Mock 3 Matching
R3_COURSES = [
    ["A", "Global Innovation Fellowship"],
    ["B", "Horizon Humanities Grant"],
    ["C", "Future Founders Venture Grant"],
    ["D", "International Climate Action Residency"]
]

R3_HEADINGS = [
    ["A", "The devastating impact of bleaching on coral health"],
    ["B", "Ecological importance and economic value of reefs"],
    ["C", "Why biological breeding alone cannot save reefs"],
    ["D", "How acidifying seawater weakens coral skeletons"],
    ["E", "The historical decline of commercial fisheries"],
    ["F", "Rising temperatures cause corals to expel algae"],
    ["G", "Cultivating and replanting heat-tolerant corals"],
    ["H", "The role of tourism in destroying coral habitats"]
]

READING_MOCK_3_PARTS = [
    (1, "Part 1 · Gap fill (Ulugh Beg Observatory)", R3_P1, [
        ("gap_fill", "Complete the notes below. Write ONE WORD or NUMBER from the text in each gap.", [
            (1, "The observatory was constructed during the ___ by Ulugh Beg.", None, "1420s", "A2"),
            (2, "The Fakhri sextant was carved directly into a trench made of ___.", None, "limestone", "B1"),
            (3, "The radius of the giant sextant was approximately ___ meters.", None, "forty|40", "A2"),
            (4, "The famous star catalog completed in 1437 was named the ___ Sultani.", None, "Zij-i|Zij", "B1"),
            (5, "The catalog accurately mapped coordinates of one thousand and ___ stars.", None, "eighteen|18|1018", "B2"),
            (6, "Today visitors can view the surviving ___ part of the original sextant.", None, "subterranean|underground", "B2")
        ])
    ]),
    (2, "Part 2 · Matching Information (Fellowships & Grants)", R3_P2, [
        ("match", "Which grant or fellowship matches each statement? Choose A, B, C or D.", [
            (7, "Which grant requires applicants to produce an investigative portfolio?", R3_COURSES, "D", "B1"),
            (8, "Which grant offers mentorship from venture capital specialists?", R3_COURSES, "C", "B1"),
            (9, "Which grant focuses on renewable energy and clean technology?", R3_COURSES, "A", "B1"),
            (10, "Which grant expects a published academic book or article within two years?", R3_COURSES, "B", "B2"),
            (11, "Which grant is located in the German city of Munich?", R3_COURSES, "A", "B1"),
            (12, "Which grant does not require a university degree to be eligible?", R3_COURSES, "C", "B2"),
            (13, "Which grant provides funding specifically for Silk Road historical research?", R3_COURSES, "B", "B1"),
            (14, "Which grant guarantees international television and media distribution?", R3_COURSES, "D", "B2")
        ])
    ]),
    (3, "Part 3 · Matching Headings (The Plight of Coral Reefs)", R3_P3, [
        ("heading", "Choose the correct heading for each paragraph (I - VI).", [
            (15, "Paragraph I", R3_HEADINGS, "B", "B2"),
            (16, "Paragraph II", R3_HEADINGS, "F", "B2"),
            (17, "Paragraph III", R3_HEADINGS, "A", "B2"),
            (18, "Paragraph IV", R3_HEADINGS, "D", "C1"),
            (19, "Paragraph V", R3_HEADINGS, "G", "B2"),
            (20, "Paragraph VI", R3_HEADINGS, "C", "C1")
        ])
    ]),
    (4, "Part 4 · Multiple Choice & T/F/NG (Bilingualism & Brain Plasticity)", R3_P4, [
        ("mcq", "Choose the correct answer based on the text.", [
            (21, "What was the prevalent belief among educators in the mid-20th century?", abc("Bilingualism accelerated reading comprehension", "Learning two languages confused children's cognitive development", "All languages should be taught simultaneously"), "b", "B2"),
            (22, "Which brain regions showed denser gray matter volume in bilingual participants?", abc("The visual cortex and cerebellum", "The temporal lobe and auditory nerve", "The anterior cingulate and dorsolateral prefrontal cortex"), "c", "C1"),
            (23, "Why does bilingualism strengthen inhibitory control?", abc("Because speakers must constantly suppress the unused language", "Because bilinguals sleep more hours per night", "Because bilingual speakers do not read paper books"), "a", "B2"),
            (24, "What clinical benefit of bilingualism did epidemiological research demonstrate?", abc("Complete immunity to neurological disorders", "Delaying dementia symptoms by four to five years", "Immediate restoration of damaged brain cells"), "b", "C1")
        ]),
        ("tfng", "Do the statements agree with the information in the text? True, False or Not Given.", [
            (25, "Pediatricians historically encouraged parents to use minority languages exclusively at home.", TFNG, "false", "B2"),
            (26, "The study at the University of Edinburgh utilized MRI brain scanning technology.", TFNG, "true", "B2"),
            (27, "Bilingual adults generally struggle when multitasking compared to monolinguals.", TFNG, "false", "B2"),
            (28, "Speaking three languages provides twice as much cognitive reserve as speaking two.", TFNG, "ng", "B2"),
            (29, "Executive control networks are responsible for selective attention and cognitive flexibility.", TFNG, "true", "B2")
        ])
    ]),
    (5, "Part 5 · Multiple Choice (The Paradox of Choice)", R3_P5, [
        ("mcq", "Choose the correct answer.", [
            (30, "What assumption has modern Western consumer culture historically maintained?", abc("That fewer choices promote happiness", "That unlimited choice is the ultimate measure of personal autonomy", "That government should regulate consumer options"), "b", "C1"),
            (31, "According to Barry Schwartz, what occurs when options exceed a reasonable threshold?", abc("Consumers make faster purchasing choices", "People feel empowered and decisive", "People suffer from cognitive overload and indecision"), "c", "C1"),
            (32, "Why does an abundance of options reduce satisfaction after a purchase is made?", abc("Because products break down more quickly", "Because buyers vividly contemplate the attractive traits of rejected options", "Because prices are always inflated in large stores"), "b", "C1"),
            (33, "What psychological mechanism causes 'post-decisional regret'?", abc("Opportunity cost and counterfactual thinking", "Lack of financial resources", "Aggressive advertising techniques"), "a", "C1"),
            (34, "What do behavioral economists recommend to resolve the paradox of choice?", abc("Banning commercial advertising completely", "Curating sensible choice architecture and intelligent default options", "Requiring consumers to take decision-making courses"), "b", "C1"),
            (35, "What is the primary thesis of the passage?", abc("Modern capitalism must eliminate supermarkets", "Excessive choice paradoxically harms human wellbeing despite the illusion of freedom", "Consumers always prefer buying products online"), "b", "C1")
        ])
    ])
]


# ==============================================================================
# READING MOCK TEST 4 (CEFR Multilevel - 35 Questions)
# ==============================================================================
R4_P1 = """The city of Margilan, nestled in the fertile Fergana Valley of eastern Uzbekistan, has been celebrated for over a millennium as the beating heart of Central Asian silk weaving. According to regional legend, silk production began here in the second century CE when sericulture secrets were brought along the ancient caravan routes from China.

The traditional production of ikat silk, locally known as abrbandi (meaning 'binding clouds'), is an extraordinarily laborious craft. It begins with the cultivation of silkworms fed solely on white mulberry leaves. Once the silkworms spin their cocoons, weavers immerse them in steaming copper vats to soften the natural sericin gum and unwind the gossamer filaments.

Next comes the dyeing process, which relies strictly on organic colorants: madder roots for vibrant ruby reds, pomegranate skins for rich yellows, and crushed walnut husks for warm earthy browns. The master craftsmen bind sections of the raw warp threads with waterproof cotton ties before immersing them in dye baths. Today, Margilan's Yodgorlik Silk Factory continues to produce world-renowned handmade silk fabrics using these ancient, eco-friendly techniques."""

R4_P2 = """A. Nordic Academic Exchange. An immersion semester at the University of Copenhagen focusing on sustainable urban development and Nordic design. Students attend seminars conducted in English, participate in cycling infrastructure workshops, and live with local host families. Monthly grant: 1,200 euros.

B. Tokyo Robotics & AI Internship. A summer fellowship in Shibuya, Tokyo, pairing computer science students with leading automated robotics laboratories. Interns work on tactile robotic grippers and assistive healthcare robots. Japanese language proficiency is not required, as lab operations are bilingual. Accommodation and flight costs are fully covered.

C. Mediterranean Marine Conservation. An experiential field program on the island of Crete, Greece. Undergraduates participate in scuba-diving surveys, sea turtle nesting protection, and coastal microplastic sampling. Field coursework includes hands-on laboratory data processing and scuba certification. Fee: 1,800 euros (scholarships available).

D. Canadian Arctic Research Expedition. A specialized autumn field semester in Whitehorse, Yukon, examining permafrost thawing and indigenous climate resilience strategies. Participants collaborate directly with First Nations community leaders and geophysical surveying teams. Cold-weather gear and Arctic logistics are provided."""

R4_P3 = """I. For over three decades, cryptography relied on mathematical problems that would take conventional supercomputers millennia to factorize, such as the RSA encryption protecting online banking and governmental communications. However, the advent of scalable quantum computing threatens to render these cryptographic systems obsolete.

II. Unlike classical binary computers, which process information in discrete bits that exist strictly as either zeros or ones, quantum processors exploit the principles of quantum mechanics. Specifically, quantum bits or qubits utilize superposition, allowing them to exist in multiple states simultaneously, and entanglement, linking qubits across distances.

III. This extraordinary computational paradigm enables quantum algorithms, such as Shor's algorithm, to evaluate millions of potential cryptographic permutations simultaneously. Calculations that would require thousands of years on a classical supercomputer could potentially be solved by an advanced quantum computer in a matter of minutes.

IV. Recognizing this looming security crisis, the National Institute of Standards and Technology (NIST) launched a global initiative to standardize post-quantum cryptography (PQC). Mathematicians around the world are developing new algorithms based on complex mathematical lattices that are theoretically impervious to quantum decryption.

V. Nevertheless, intelligence analysts warn of a covert threat dubbed 'harvest now, decrypt later'. Hostile entities are actively intercepting and storing vast petabytes of encrypted sensitive communications today, anticipating that future quantum machines will effortlessly decrypt these archives within the coming decade.

VI. Consequently, the transition to quantum-resilient infrastructure is not a distant prospective priority, but an urgent operational imperative. Major financial institutions, telecommunication backbones, and healthcare databases must upgrade their cryptographic frameworks before the first cryptographically relevant quantum computer arrives."""

R4_P4 = """In modern psychology, the concept of 'flow'—popularized by Hungarian-American psychologist Mihaly Csikszentmihalyi—refers to an optimal state of consciousness wherein an individual becomes completely immersed in an activity with intense focus and enjoyment. During flow, self-consciousness vanishes, temporal perception becomes distorted (hours seem to pass like minutes), and performance reaches peak efficiency.

Neurobiological studies indicate that flow is characterized by a temporary down-regulation of the brain's prefrontal cortex, a state known as 'transient hypofrontality'. The prefrontal cortex is the seat of self-monitoring, analytical doubt, and inner monologue. By quieting this cerebral inner critic, the brain frees up computational bandwidth for rapid pattern recognition and instinctive decision-making. Simultaneously, the brain releases a potent cascade of neurochemicals: dopamine, norepinephrine, endorphins, anandamide, and serotonin.

To enter this psychological state, three conditions must align: clear proximal goals, immediate feedback on progress, and an optimal balance between the difficulty of the challenge and the individual's skillset. If the task is too easy, apathy or boredom results; if the challenge severely exceeds one's competence, debilitating anxiety takes over. When challenge and skill match at the edge of one's ability, flow emerges."""

R4_P5 = """As urbanization accelerates worldwide, modern cities increasingly resemble impermeable expanses of asphalt and concrete that generate severe urban heat island effects. During summer months, metropolitan temperatures frequently exceed surrounding rural countryside by five to eight degrees Celsius, elevating energy consumption, exacerbating respiratory ailments, and degrading civic quality of life.

In response, progressive municipal planners are championing 'urban rewilding'—the strategic reintroduction of indigenous flora, fauna, and dynamic ecological processes directly into metropolitan landscapes. Unlike conventional manicured parks with sterile lawns and non-native ornamental plants that require constant watering and pesticides, rewilded spaces prioritize native perennial species, urban wetlands, and micro-forests planted using the Japanese Miyawaki methodology.

Empirical studies from Melbourne, Rotterdam, and Singapore reveal that rewilded green infrastructure cools urban microclimates through enhanced evapotranspiration, while simultaneously absorbing millions of liters of storm runoff to prevent disastrous flash floods. Furthermore, biodiverse urban greenery demonstrably lowers airborne particulate matter by filtering soot and nitrogen dioxide through leaf canopies. Beyond these environmental services, regular contact with wilder, dynamic urban nature fosters psychological restoration, lowering stress and fostering social cohesion in densely populated districts."""


R4_COURSES = [
    ["A", "Nordic Academic Exchange"],
    ["B", "Tokyo Robotics & AI Internship"],
    ["C", "Mediterranean Marine Conservation"],
    ["D", "Canadian Arctic Research Expedition"]
]

R4_HEADINGS = [
    ["A", "How quantum bits leverage superposition and entanglement"],
    ["B", "Urgent necessity to upgrade cryptographic networks today"],
    ["C", "Developing new mathematical lattices to withstand quantum attacks"],
    ["D", "Why quantum computers will completely replace desktop PCs"],
    ["E", "The hidden danger of harvesting encrypted data for future decryption"],
    ["F", "Conventional encryption relies on complex classical math problems"],
    ["G", "How quantum algorithms factorize cryptographic keys in minutes"],
    ["H", "Financial costs of manufacturing quantum microchips"]
]

READING_MOCK_4_PARTS = [
    (1, "Part 1 · Gap fill (Margilan Silk Weaving)", R4_P1, [
        ("gap_fill", "Complete the notes below. Write ONE WORD or NUMBER from the text in each gap.", [
            (1, "Margilan is situated in the fertile ___ Valley in eastern Uzbekistan.", None, "Fergana", "A2"),
            (2, "Local tradition claims sericulture arrived in the ___ century CE.", None, "second|2nd|2", "A2"),
            (3, "The silkworms are fed exclusively on leaves from the ___ tree.", None, "mulberry", "B1"),
            (4, "Weavers boil cocoons in large ___ vats to soften the natural gum.", None, "copper", "B1"),
            (5, "Bright yellow dye is organically extracted from the skins of ___.", None, "pomegranate|pomegranates", "B2"),
            (6, "Today, handmade silks continue to be crafted at the ___ Factory.", None, "Yodgorlik", "B2")
        ])
    ]),
    (2, "Part 2 · Matching Information (Study & Internship Opportunities)", R4_P2, [
        ("match", "Which program matches each description? Choose A, B, C or D.", [
            (7, "Which program includes certified training in scuba-diving?", R4_COURSES, "C", "B1"),
            (8, "Which program fully covers both airfare and accommodation expenses?", R4_COURSES, "B", "B2"),
            (9, "Which program allows students to study sustainable cycling and design in Copenhagen?", R4_COURSES, "A", "B1"),
            (10, "Which program examines indigenous climate resilience in the Yukon territory?", R4_COURSES, "D", "B2"),
            (11, "Which program focuses on assistive healthcare and tactile robotics?", R4_COURSES, "B", "B1"),
            (12, "Which program provides students with cold-weather survival gear?", R4_COURSES, "D", "B1"),
            (13, "Which program involves turtle nesting conservation and plastic sampling?", R4_COURSES, "C", "B1"),
            (14, "Which program includes living with a local host family?", R4_COURSES, "A", "B2")
        ])
    ]),
    (3, "Part 3 · Matching Headings (Quantum Computing & Cryptography)", R4_P3, [
        ("heading", "Choose the correct heading for each paragraph (I - VI).", [
            (15, "Paragraph I", R4_HEADINGS, "F", "B2"),
            (16, "Paragraph II", R4_HEADINGS, "A", "B2"),
            (17, "Paragraph III", R4_HEADINGS, "G", "B2"),
            (18, "Paragraph IV", R4_HEADINGS, "C", "C1"),
            (19, "Paragraph V", R4_HEADINGS, "E", "C1"),
            (20, "Paragraph VI", R4_HEADINGS, "B", "C1")
        ])
    ]),
    (4, "Part 4 · Multiple Choice & T/F/NG (The Psychology of Flow State)", R4_P4, [
        ("mcq", "Choose the correct answer based on the text.", [
            (21, "What happens to a person's perception of time during the flow state?", abc("Time appears to crawl extraordinarily slowly", "Hours seem to pass rapidly like minutes", "Time awareness becomes hyper-acute"), "b", "B2"),
            (22, "What neurological change defines 'transient hypofrontality'?", abc("Hyperactivation of memory storage", "A temporary down-regulation of the prefrontal cortex", "Decreased circulation of blood to optic nerves"), "b", "C1"),
            (23, "Why is quieting the prefrontal cortex beneficial for high performance?", abc("It eliminates physical exhaustion", "It silences analytical doubt and inner critique", "It induces immediate deep sleep"), "b", "C1"),
            (24, "What emotional state is triggered when challenge vastly outweighs skill?", abc("Apathy and boredom", "Immediate flow", "Debilitating anxiety"), "c", "B2")
        ]),
        ("tfng", "Do the statements agree with the information in the text? True, False or Not Given.", [
            (25, "Mihaly Csikszentmihalyi first introduced the psychological concept of flow.", TFNG, "true", "B1"),
            (26, "The brain releases neurochemicals such as dopamine and serotonin during flow.", TFNG, "true", "B2"),
            (27, "Athletes experience flow state more frequently than musicians or painters.", TFNG, "ng", "B2"),
            (28, "Flow can easily occur even when a task lacks immediate feedback.", TFNG, "false", "B2"),
            (29, "Boredom typically arises when a challenge is too simple for an individual's skill level.", TFNG, "true", "B1")
        ])
    ]),
    (5, "Part 5 · Multiple Choice (Urban Rewilding & Megacities)", R4_P5, [
        ("mcq", "Choose the correct answer.", [
            (30, "Why do contemporary metropolitan centers suffer from urban heat islands?", abc("Excessive use of glass in residential skyscrapers", "Impermeable asphalt and concrete that absorb solar heat", "Lack of public transportation networks"), "b", "C1"),
            (31, "How does urban rewilding differ fundamentally from traditional urban landscaping?", abc("It forbids human visitors from entering", "It incorporates native flora, micro-forests and self-sustaining ecological processes", "It costs significantly more in chemical fertilizers"), "b", "C1"),
            (32, "What is a signature characteristic of the Miyawaki method?", abc("Creating dense native micro-forests", "Planting sterile imported grass", "Installing concrete planters"), "a", "C1"),
            (33, "How does rewilded greenery assist in preventing urban flash flooding?", abc("By evaporating chemical pollutants", "By absorbing storm runoff into permeable native soils and wetlands", "By constructing concrete underground spillways"), "b", "C1"),
            (34, "What public health benefit is attributed to mature tree canopies in cities?", abc("Increased sunlight penetration", "Filtering particulate matter and soot from ambient air", "Eliminating humidity entirely"), "b", "C1"),
            (35, "What is the primary conclusion of the text?", abc("Cities must be abandoned in favor of countryside living", "Rewilding offers proven ecological, climate and psychological benefits for modern cities", "Parks should only feature non-native decorative flowers"), "b", "C1")
        ])
    ])
]


# ==============================================================================
# LISTENING MOCK TEST 1 (CEFR Multilevel - 35 Questions)
# ==============================================================================
L1_P1_AUDIO_SCRIPT = """Narrator: CEFR Multilevel Listening Mock Test 1. Part 1. You will hear four short conversations. Answer questions 1 to 8.

Conversation 1:
Woman: Good morning, Metro Transit information. How can I assist you?
Man: Hello, I need to take the express train from Central Station to the international airport tomorrow morning. What time does the earliest express leave?
Woman: The first direct express departs at five thirty AM, and it takes exactly twenty-five minutes.
Man: Wonderful. And do I need to book my ticket in advance?
Woman: It is recommended, but you can also purchase it directly at platform seven using a contactless bank card.

Conversation 2:
Man: Hi Sarah, are you going to the campus fitness club after the chemistry lecture?
Woman: I wanted to, but my membership expired yesterday. I need to renew it at the student reception.
Man: How much is the semester renewal for undergraduates?
Woman: It is forty-five pounds for six months, which includes access to the swimming pool and indoor tennis courts.
Man: That's a great deal. Let's walk over together after lunch.

Conversation 3:
Woman: Dr. Watson's dental clinic, can I help you?
Man: Good afternoon, I have a dental cleaning appointment scheduled for Thursday at three PM under the name David Miller. Unfortunately, I have a university seminar at that time. Can I reschedule for Friday?
Woman: Let me check our calendar, Mr. Miller. On Friday we have an opening at eleven fifteen in the morning, or at four thirty in the afternoon.
Man: Eleven fifteen in the morning would suit me perfectly.
Woman: Excellent, I have updated your appointment for Friday at eleven fifteen.

Conversation 4:
Woman: Excuse me, is this the customer desk for international courier parcel collection?
Man: Yes, it is. Do you have your tracking dispatch code?
Woman: Yes, the reference code is TR-eighty-four-two-zero.
Man: Let me retrieve the box from the warehouse... Here it is. Please sign on the digital screen and remember to present a valid photo ID before leaving."""

L1_P2_AUDIO_SCRIPT = """Narrator: Part 2. You will hear a museum director introducing the newly renovated Maritime Heritage Center. Answer questions 9 to 16.

Director: Welcome, ladies and gentlemen, to the Maritime Heritage Center. As you know, our coastal town was once one of the most prosperous shipbuilding hubs in northern Europe. Following an eighteen-month restoration project supported by the National Heritage Lottery, we are thrilled to reopen our doors with brand-new interactive galleries and preserved historical vessels.

Before you begin your self-guided tour, allow me to point out our major permanent exhibitions. Directly to your right in Hall A, you will find 'Life on the High Seas', which displays authentic sea chests, navigation chronometers, and handwritten ship logs from nineteenth-century whalers and merchant schooners. 

Proceeding straight ahead through the glass archway leads you into the shipyard dockyard pavilion. Here, visitors can board our proudest possession—the three-masted wooden cutter named 'The Sea Osprey', constructed in eighteen seventy-eight. Children can turn the wooden steering helm, explore the captain's private cabin, and experience our immersive storm simulator.

For those interested in underwater archaeology, Hall C hosts 'Treasures from the Deep'. This exhibit showcases gold bullion, porcelain pottery, and bronze cannons recovered by deep-sea robotic submersibles from the Spanish wreck of San Lorenzo, which sank off our headland during the Great Gale of seventeen ninety-four.

A few practical housekeeping notes: photography without flash is permitted throughout the galleries. Guided audio headsets are available at the information desk in seven languages at no extra charge. Our rooftop café serves fresh organic seafood and local pastries, offering panoramic vistas across the harbor. We ask that all visitors respect our fragile artifacts and ensure mobile phones are kept on silent mode. Thank you, and enjoy your visit."""

L1_P3_AUDIO_SCRIPT = """Narrator: Part 3. You will hear two environmental science students, Liam and Chloe, discussing their final-year research presentation on geothermal energy with their academic advisor, Professor Evans. Answer questions 17 to 24.

Professor Evans: Good morning, Chloe, Liam. Come in and take a seat. As our departmental presentation day is next Tuesday, I wanted to review your draft slides on geothermal power systems. How is the analysis coming along?

Liam: Good morning, Professor. We've gathered extensive empirical data from operational plants in Iceland, Kenya, and New Zealand. Our main objective is to evaluate whether enhanced geothermal systems—or EGS—can be realistically deployed in non-volcanic regions.

Chloe: Exactly. Historically, conventional geothermal plants required high-temperature hydro-thermal reservoirs located near active tectonic fault lines. But with deep closed-loop drilling technology, engineers can now drill four to five kilometers down into hot crystalline rock virtually anywhere on Earth, pumping fluid down to extract heat without requiring natural underground steam.

Professor Evans: That's a critical distinction to highlight. However, what about the public apprehension regarding micro-seismic activity? Induced earthquakes have halted geothermal projects before, most notably in Basel, Switzerland, and Pohang, South Korea. Have you addressed that in your risk evaluation section?

Liam: Yes, Professor. We dedicated an entire section to seismic monitoring. Modern EGS projects utilize gentle hydraulic shearing rather than explosive high-pressure fracturing. Furthermore, real-time micro-seismic sensor arrays automatically throttle injection pressures if acoustic vibrations exceed zero point five on the Richter scale.

Chloe: In addition, we conducted a comparative lifecycle emissions audit. While solar panels and wind turbines generate zero operational emissions, their upstream manufacturing and rare-earth mineral extraction carry noticeable carbon footprints. Geothermal plants occupy eighty percent less surface land area per megawatt-hour produced and deliver continuous, twenty-four-seven baseload power, irrespective of weather conditions.

Professor Evans: Outstanding work. Just ensure you refine the conclusion slide. Emphasize that while capital expenditure for initial drilling remains high, government subsidies and economies of scale from oil and gas drilling equipment are driving costs down rapidly. Make sure your presentation finishes strictly within the twelve-minute limit."""

L1_P4_AUDIO_SCRIPT = """Narrator: Part 4. You will hear a lecturer discussing the engineering and architectural design of ancient Roman aqueduct systems. Answer questions 25 to 35.

Lecturer: Today we shall examine one of the crowning triumphs of classical antiquity: the Roman aqueduct. Between three twelve BCE and the late third century CE, Roman engineers constructed eleven major aqueducts supplying the imperial capital alone, delivering over one million cubic meters of fresh mountain water every single day.

A widespread misconception propagated by romantic landscape paintings is that aqueducts were primarily massive elevated stone arcades spanning hundreds of miles. In reality, elevated bridges comprised less than twenty percent of the total network. Over eighty percent of the aqueduct conduit ran entirely underground. Underground tunneling protected the water supply from surface contamination, evaporation, and extreme summer heat, while making the infrastructure impervious to hostile military destruction during wartime.

The defining engineering genius of the Roman system lay in their mastery of the gravitational gradient. Roman builders did not possess mechanical pumps; the entire distribution network functioned strictly by gravity. The surveyors, known as libratores, used specialized precision instruments such as the chorobates—a twenty-foot wooden leveling bench equipped with water channels and plumb bobs—and the groma for tracing straight alignments.

The target incline was extraordinarily subtle, frequently descending as little as thirty centimeters per kilometer. If the channel slope was too steep, rapid water velocity would erode the internal hydraulic mortar lining. Conversely, if the gradient was too flat, water would become stagnant and silt would accumulate, clogging the waterway.

The internal channel, termed the specus, was lined with opus signinum, a revolutionary waterproof concrete composed of crushed terracotta pottery, volcanic pozzolana ash, and slaked lime. At regular intervals, engineers constructed settling tanks, or piscinae limariae, where the velocity of the water slowed down, allowing heavy sediment, silt, and sand to deposit at the bottom before clean water flowed onward into urban public fountains, bathhouses, and private estates."""


# Questions for Listening Mock 1
LISTENING_MOCK_1_PARTS = [
    (1, "Part 1 · Everyday Conversations", L1_P1_AUDIO_SCRIPT, [
        ("gap_fill", "Questions 1-4. Complete the notes below. Write ONE WORD OR A NUMBER.", [
            (1, "The earliest express train to the airport leaves at ___ AM.", None, "5:30|5.30|five thirty", "A2"),
            (2, "The express train takes ___ minutes to reach the terminal.", None, "25|twenty-five|twenty five", "A2"),
            (3, "The six-month campus gym membership costs ___ pounds.", None, "45|forty-five|forty five", "A2"),
            (4, "The Friday dental appointment is confirmed for ___ in the morning.", None, "11:15|11.15|eleven fifteen", "B1")
        ]),
        ("mcq", "Questions 5-8. Choose the correct answer.", [
            (5, "Where can passengers buy express train tickets at the station?", abc("Online only", "From platform seven", "Inside the train carriage"), "b", "A2"),
            (6, "What facilities are included in the campus gym membership?", abc("Sauna and spa", "Pool and tennis courts", "Yoga classes only"), "b", "B1"),
            (7, "Why did David Miller reschedule his dental appointment?", abc("He was feeling sick", "He had a university seminar", "His car broke down"), "b", "B1"),
            (8, "What must the customer present before taking the courier parcel?", abc("A photo ID", "A payment receipt", "A printed confirmation letter"), "a", "A2")
        ])
    ]),
    (2, "Part 2 · Maritime Heritage Center", L1_P2_AUDIO_SCRIPT, [
        ("mcq", "Questions 9-12. Choose the correct answer A, B or C.", [
            (9, "How long did the museum renovation project take?", abc("Twelve months", "Eighteen months", "Two years"), "b", "B1"),
            (10, "What is displayed in Hall A ('Life on the High Seas')?", abc("Modern military uniforms", "Nineteenth-century whalers' logs and chronometers", "Underwater photography equipment"), "b", "B1"),
            (11, "When was the cutter ship 'The Sea Osprey' built?", abc("In 1794", "In 1878", "In 1912"), "b", "B1"),
            (12, "Where were the artifacts in Hall C recovered from?", abc("The seabed of the Pacific", "The sunken Spanish wreck of San Lorenzo", "An abandoned pirate cove"), "b", "B2")
        ]),
        ("tfng", "Questions 13-16. Do the statements agree with the speaker? True, False or Not Given.", [
            (13, "Flash photography is strictly prohibited inside the museum galleries.", TFNG, "true", "B1"),
            (14, "Audio headsets require an additional rental fee of five pounds.", TFNG, "false", "B1"),
            (15, "The rooftop café offers panoramic views across the town harbor.", TFNG, "true", "A2"),
            (16, "The museum plans to open an outdoor aquarium next summer.", TFNG, "ng", "B2")
        ])
    ]),
    (3, "Part 3 · Academic Discussion (Geothermal Energy)", L1_P3_AUDIO_SCRIPT, [
        ("mcq", "Questions 17-24. Choose the correct answer A, B or C.", [
            (17, "What is the primary focus of Liam and Chloe's research?", abc("Solar power storage in batteries", "Deploying enhanced geothermal systems in non-volcanic regions", "Mining lithium in volcanic areas"), "b", "B2"),
            (18, "How deep must closed-loop geothermal wells be drilled?", abc("One to two kilometers", "Four to five kilometers", "Over ten kilometers"), "b", "B2"),
            (19, "Why were previous geothermal projects halted in Basel and South Korea?", abc("Financial bankruptcy", "Induced micro-seismic activity", "Lack of underground groundwater"), "b", "B2"),
            (20, "How do modern EGS projects prevent dangerous induced earthquakes?", abc("By using gentle hydraulic shearing and real-time acoustic sensors", "By drilling only during the winter months", "By filling underground fissures with liquid concrete"), "a", "C1"),
            (21, "According to Chloe, what ecological advantage does geothermal power offer over solar arrays?", abc("Zero capital cost", "Occupying 80% less surface land area per megawatt-hour", "Requiring no maintenance staff"), "b", "C1"),
            (22, "What reliability benefit does geothermal power provide?", abc("It is portable", "It produces continuous baseload power regardless of weather", "It uses ocean tidal currents"), "b", "B2"),
            (23, "What factor is currently helping to reduce geothermal drilling costs?", abc("Tax increases on fossil fuels", "Utilizing equipment and scale from the oil and gas sector", "Volunteers doing the drilling"), "b", "C1"),
            (24, "What time limit did Professor Evans set for their presentation?", abc("Ten minutes", "Twelve minutes", "Fifteen minutes"), "b", "B1")
        ])
    ]),
    (4, "Part 4 · Roman Aqueduct Architecture", L1_P4_AUDIO_SCRIPT, [
        ("gap_fill", "Questions 25-35. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER.", [
            (25, "By the late third century CE, eleven aqueducts supplied over one million ___ meters of water daily.", None, "cubic", "B1"),
            (26, "Over eighty percent of the aqueduct network was constructed ___.", None, "underground", "B1"),
            (27, "Subterranean channels protected the water from contamination and intense summer ___.", None, "heat", "A2"),
            (28, "The entire water distribution network operated strictly by ___.", None, "gravity", "B1"),
            (29, "Roman surveyors who mapped the aqueduct routes were known as ___.", None, "libratores", "C1"),
            (30, "The chorobates was a twenty-foot leveling bench equipped with water channels and plumb ___.", None, "bobs", "C1"),
            (31, "The subtle gradient descended as little as ___ centimeters per kilometer.", None, "thirty|30", "B2"),
            (32, "An overly steep slope would erode the protective internal ___ lining.", None, "mortar", "B2"),
            (33, "The interior water channel of the aqueduct was called the ___.", None, "specus", "C1"),
            (34, "Opus signinum concrete was formulated with crushed terracotta pottery and volcanic ___ ash.", None, "pozzolana", "C1"),
            (35, "Settling tanks, or piscinae limariae, allowed heavy ___ to deposit at the bottom.", None, "sediment|silt", "C1")
        ])
    ])
]


# ==============================================================================
# LISTENING MOCK TEST 2 (CEFR Multilevel - 35 Questions)
# ==============================================================================
L2_P1_AUDIO_SCRIPT = """Narrator: CEFR Multilevel Listening Mock Test 2. Part 1. You will hear four short conversations. Answer questions 1 to 8.

Conversation 1:
Woman: Good morning, City Central Library. How may I direct your call?
Man: Hello, I would like to book one of your private soundproof study rooms for tomorrow afternoon. Are any available?
Woman: Room four on the second floor is available from two PM until five PM.
Man: That works well for me. Do I need my student library card number?
Woman: Yes please, what is your six-digit membership ID?
Man: It is seven-zero-three-nine-one-five.
Woman: Thank you, room four is reserved under your ID from two to five PM.

Conversation 2:
Man: Excuse me, does this express ferry go to Saint Jude Island?
Woman: No sir, this is the cargo ferry for vehicle transport. The passenger catamaran departs from pier three at twenty minutes past the hour.
Man: And how long is the crossing over to the island?
Woman: Approximately thirty-five minutes, depending on the tidal swell.
Man: Thank you very much!

Conversation 3:
Woman: Hello Mark, did you finish editing our biology laboratory report on enzymatic activity?
Man: Almost, I'm just completing the statistical error margin graphs. Did Professor Jenkins say whether the word count limit includes the appendix?
Woman: She explicitly mentioned that the two-thousand-word limit excludes both the bibliography and data appendices.
Man: What a relief! That gives us plenty of room for our microscopy photographs. Let's submit the PDF before five PM today.

Conversation 4:
Man: Front desk, this is reception. Good evening.
Woman: Hello, I am calling from room three hundred and twelve. The hot water in our shower seems to be lukewarm, and the air conditioning remote has run out of battery.
Man: My sincere apologies for the inconvenience, madam. I will send our floor maintenance engineer to your room immediately with fresh batteries and inspect the hot water valve within ten minutes.
Woman: Thank you, I appreciate the prompt service."""

L2_P2_AUDIO_SCRIPT = """Narrator: Part 2. You will hear an educational coordinator giving a talk to new volunteers at an urban wildlife sanctuary. Answer questions 9 to 16.

Coordinator: Good morning, everyone, and welcome to the Oakwood Wildlife Rehabilitation Sanctuary. We are genuinely grateful that you have chosen to dedicate your weekends to supporting our rescue efforts. As urban sprawl expands across our county, local wildlife encounters increasing dangers—from vehicle collisions and toxic domestic pesticides to loss of natural nesting corridors.

Our sanctuary was established twenty-five years ago by Dr. Eleanor Vance on what was formerly an abandoned limestone quarry. Today, we span over sixty hectares of restored wetlands, deciduous woodland, and dedicated veterinary clinics. Last year alone, our staff and volunteers treated over three thousand injured mammals, birds of prey, and native reptiles.

Let me outline the volunteer duties assigned to your groups today. Group A will be working alongside our veterinary nurses in the raptor aviary. Your primary task involves preparing dietary rations—weighing raw food portions and replenishing clean water basins for recovering owls and kestrels. Please remember that all volunteers inside the raptor enclosure must wear thick leather protective gauntlets at all times.

Group B will assist our field botanists in Sector 4 along the willow marsh. You will be planting native aquatic sedges and removing invasive Himalayan balsam weeds that threaten our local dragonfly breeding ponds. Sturdy rubber boots and waterproof gardening gloves are compulsory for this sector.

Finally, Group C will be stationed at the visitor welcome pavilion. You will distribute educational trail maps, guide visiting school groups, and answer general inquiries regarding our resident hedgehogs and red squirrels. 

A vital safety announcement: under no circumstances should any volunteer handle unquarantined animals without direct supervision from a certified wildlife rehabilitator. In case of any animal bite or claw scratch, report immediately to the first aid station located beside the administration lodge. Thank you, and let's make today a rewarding experience!"""

L2_P3_AUDIO_SCRIPT = """Narrator: Part 3. You will hear a discussion between an archaeology graduate student named Sophie, her peer Julian, and their department head, Dr. Thorne, regarding the use of LiDAR satellite remote sensing in Central America. Answer questions 17 to 24.

Dr. Thorne: Good afternoon, Sophie, Julian. I've read your preliminary report on the aerial laser scanning survey conducted over the Petén jungle basin. The results look truly revolutionary.

Julian: Thank you, Dr. Thorne. Honestly, LiDAR—light detection and ranging—has completely transformed Mayan archaeology. In the past, ground surveying through dense subtropical jungle required chopping through thick canopy with machetes. A team could spend months mapping a mere square kilometer.

Sophie: Exactly. But with airborne LiDAR, an airplane flying at an altitude of two thousand meters pulses hundreds of thousands of laser beams per second toward the forest floor. Specialized software algorithms then strip away the vegetative canopy, revealing the bare earth topography beneath.

Dr. Thorne: And what were the most startling discoveries revealed beneath the jungle canopy?

Julian: We previously assumed that classic Mayan settlements were isolated city-states separated by uninhabited wilderness. However, the 3D elevation models revealed a contiguous, interconnected megalopolis. We identified over sixty thousand hidden structures: elevated stone causeways connecting distant ceremonial centers, agricultural terraces, irrigation canals, and defensive fortifications.

Sophie: The agricultural engineering was particularly mind-blowing. The scans revealed vast networks of raised wetland fields crisscrossed by drainage canals, proving that the Mayans actively engineered swamps to cultivate intensive crops of maize, beans, and cacao. This explains how the region sustained an estimated population of over ten million people, far higher than previous historical estimates.

Dr. Thorne: That fundamentally challenges the outdated narrative that Mayan agriculture relied exclusively on slash-and-burn shifting cultivation. How do you intend to structure your final dissertation chapter?

Julian: We plan to combine the LiDAR data with ground-truthing excavations this coming summer. We have selected four targeted anomalies—what appear to be subterranean stone burial chambers and a defensive moat—for stratigraphic excavation.

Dr. Thorne: Splendid plan. Ground-truthing is indispensable. Ensure your methodology section details how GPS coordinates were synchronized with the aerial point clouds."""

L2_P4_AUDIO_SCRIPT = """Narrator: Part 4. You will hear a marine biologist giving a lecture on the fascinating adaptations of bioluminescent organisms in the oceanic abyss. Answer questions 25 to 35.

Lecturer: Beyond the depth of two hundred meters, sunlight rapidly dissipates, until at one thousand meters—the beginning of the bathypelagic zone—the ocean enters a realm of perpetual, absolute darkness. Yet this abyss is not dark in reality; it sparkles with living light. Marine scientists estimate that over seventy-five percent of deep-sea pelagic organisms possess the ability to produce bioluminescence.

Bioluminescence is fundamentally a chemical reaction that generates cold light, meaning less than twenty percent of the energy is lost as thermal heat. The basic biochemical process requires two fundamental components: a light-emitting pigment called luciferin, and an enzyme known as luciferase. In the presence of oxygen, and often triggered by calcium ions or ATP, luciferase catalyzes the oxidation of luciferin, releasing energy in the form of visible photons.

The vast majority of marine bioluminescence is emitted in the blue-green spectrum, specifically at wavelengths between four hundred and seventy and four hundred and ninety nanometers. This is not coincidental; blue-green light travels furthest through seawater, and the eyes of deep-sea predators and prey are evolutionary tuned to perceive precisely these wavelengths.

Creatures in the abyss harness bioluminescence for four primary evolutionary purposes. The first is hunting and lure predation. The most famous example is the female anglerfish, which dangles a modified glowing dorsal spine, called an esca, containing symbiotic luminous bacteria directly in front of its cavernous jaws to entice unsuspecting prey.

The second purpose is defensive camouflage through counterillumination. Midwater predators look upward toward the surface to detect the dark silhouettes of prey against the faint downwelling sunlight. Organisms like the lanternfish and velvet belly lanternshark possess rows of ventral light-producing organs called photophores. By matching the intensity and color of downwelling sunlight, these animals erase their shadow, becoming virtually invisible from below.

A third function is evasive distraction. The deep-sea vampire squid, when threatened, does not squirt dark melanin ink, which would be useless in the dark. Instead, it ejects a cloud of glowing luminescent mucus from the tips of its arms, leaving predators blinded and bewildered while it slips away into the blackness.

Finally, bioluminescence serves as a vital tool for intraspecific communication and species-specific mate attraction in an environment devoid of physical landmarks."""


# Questions for Listening Mock 2
LISTENING_MOCK_2_PARTS = [
    (1, "Part 1 · Short Everyday Encounters", L2_P1_AUDIO_SCRIPT, [
        ("gap_fill", "Questions 1-4. Complete the notes. Write ONE WORD OR A NUMBER.", [
            (1, "The private library room reserved is number ___.", None, "four|4", "A2"),
            (2, "The student's library membership ID is ___.", None, "703915", "A2"),
            (3, "The passenger catamaran to Saint Jude leaves at twenty minutes ___ the hour.", None, "past", "B1"),
            (4, "The sea crossing on the catamaran takes approximately ___ minutes.", None, "35|thirty-five|thirty five", "A2")
        ]),
        ("mcq", "Questions 5-8. Choose the correct answer.", [
            (5, "Where does the passenger ferry to Saint Jude Island depart from?", abc("Pier three", "Platform four", "Central dock"), "a", "A2"),
            (6, "What does the 2,000-word limit on the biology report exclude?", abc("The introduction and conclusion", "The bibliography and data appendices", "The method section"), "b", "B1"),
            (7, "What problem did the hotel guest in room 312 report?", abc("Broken window and dirty towels", "Lukewarm shower and dead A/C remote battery", "Noisy neighbors in the hallway"), "b", "B1"),
            (8, "How quickly did the hotel receptionist promise to send the maintenance engineer?", abc("Within ten minutes", "In half an hour", "Tomorrow morning"), "a", "A2")
        ])
    ]),
    (2, "Part 2 · Wildlife Sanctuary Volunteer Briefing", L2_P2_AUDIO_SCRIPT, [
        ("mcq", "Questions 9-12. Choose the correct answer A, B or C.", [
            (9, "When was the Oakwood Wildlife Sanctuary founded?", abc("Ten years ago", "Twenty-five years ago", "Fifty years ago"), "b", "B1"),
            (10, "What was the sanctuary site used for prior to restoration?", abc("A commercial cattle farm", "An abandoned limestone quarry", "A municipal landfill"), "b", "B2"),
            (11, "What safety gear must volunteers in Group A wear inside the raptor aviary?", abc("Protective face masks", "Thick leather gauntlets", "Plastic safety aprons"), "b", "B1"),
            (12, "What invasive weed will Group B remove from the willow marsh?", abc("Japanese knotweed", "Himalayan balsam", "Giant hogweed"), "b", "B2")
        ]),
        ("tfng", "Questions 13-16. Do the statements agree with the speaker? True, False or Not Given.", [
            (13, "Last year the sanctuary treated over three thousand injured wild animals.", TFNG, "true", "B1"),
            (14, "Group C will conduct guided night walks through the bat forest.", TFNG, "ng", "B2"),
            (15, "Volunteers are allowed to handle quarantined animals without supervision.", TFNG, "false", "B1"),
            (16, "The first aid clinic is located directly beside the administration lodge.", TFNG, "true", "A2")
        ])
    ]),
    (3, "Part 3 · Academic Discussion (LiDAR in Mayan Archaeology)", L2_P3_AUDIO_SCRIPT, [
        ("mcq", "Questions 17-24. Choose the correct answer A, B or C.", [
            (17, "What environmental obstacle historically hindered archaeological mapping in Central America?", abc("Arid desert sandstorms", "Dense subtropical jungle canopy", "Extreme freezing temperatures"), "b", "B1"),
            (18, "How does LiDAR technology reveal underlying terrain through forests?", abc("By melting the foliage with infrared heat", "By pulsing laser beams and stripping away tree canopy with algorithms", "By using satellite optical photography"), "b", "B2"),
            (19, "What did the LiDAR 3D models reveal about ancient Mayan settlement patterns?", abc("That cities were isolated and scattered", "A contiguous, interconnected megalopolis with over 60,000 structures", "That Mayans lived entirely in cliff dwellings"), "b", "B2"),
            (20, "What agricultural discovery surprised the researchers?", abc("Hydroponic greenhouses", "Vast networks of raised wetland fields and drainage canals in swamps", "Imported chemical fertilizers"), "b", "C1"),
            (21, "What does the engineered wetland system suggest about the regional population?", abc("That it sustained over ten million inhabitants", "That the civilization was starving", "That settlements were only temporary"), "a", "C1"),
            (22, "What outdated theory about Mayan farming did this discovery contradict?", abc("That they grew maize and squash", "That they relied exclusively on slash-and-burn shifting cultivation", "That they traded with neighboring tribes"), "b", "C1"),
            (23, "What is Julian and Sophie's next research step this summer?", abc("Publishing a magazine article", "Conducting ground-truthing excavations at targeted anomalies", "Purchasing their own survey aircraft"), "b", "B2"),
            (24, "What does Dr. Thorne advise them to emphasize in their methodology section?", abc("The total financial cost of the flight hours", "How GPS coordinates were synchronized with aerial point clouds", "The history of Central American aviation"), "b", "C1")
        ])
    ]),
    (4, "Part 4 · Marine Bioluminescence in the Abyss", L2_P4_AUDIO_SCRIPT, [
        ("gap_fill", "Questions 25-35. Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER.", [
            (25, "Complete darkness begins at a depth of one thousand meters in the ___ zone.", None, "bathypelagic", "C1"),
            (26, "Over ___ percent of deep-sea pelagic organisms produce bioluminescence.", None, "75|seventy-five|seventy five", "B1"),
            (27, "Bioluminescence produces cold light, losing less than twenty percent as ___ heat.", None, "thermal", "B2"),
            (28, "The reaction requires a light-emitting pigment called luciferin and an enzyme named ___.", None, "luciferase", "C1"),
            (29, "Most marine light is emitted in the ___ spectrum.", None, "blue-green|blue green", "B2"),
            (30, "The female anglerfish lures prey with a glowing dorsal organ called an ___.", None, "esca", "C1"),
            (31, "The anglerfish lure glows due to the presence of symbiotic luminous ___.", None, "bacteria", "B1"),
            (32, "The defensive technique of matching downwelling light is known as ___.", None, "counterillumination", "C1"),
            (33, "Ventral light-producing organs found on lanternfish are called ___.", None, "photophores", "C1"),
            (34, "When threatened, the vampire squid releases a cloud of glowing luminescent ___.", None, "mucus", "B2"),
            (35, "Bioluminescent light also functions as an essential signal for attracting a ___ in the dark.", None, "mate", "B1")
        ])
    ])
]


# ==============================================================================
# EXPANDED WRITING PROMPTS (7 New Authentic DTM Prompts)
# ==============================================================================
NEW_WRITING_PROMPTS = [
    ("formal_letter", "Letter of Inquiry Regarding University Scholarship", 120, 180, 20,
     "You are planning to apply for a Master's degree scholarship at an international university in the UK. Write a formal letter of inquiry to the University Admissions and Scholarship Committee.\n\nIn your letter:\n- state which program you wish to study and explain your academic background\n- ask about specific eligibility criteria and financial coverage of the scholarship\n- inquire about application deadlines and required supporting documents.\nWrite 120-180 words."),

    ("formal_letter", "Complaint to Local Municipal Council About Road Safety", 120, 180, 20,
     "You live near a busy primary school where traffic speeds are dangerously high and pedestrian crossings are inadequate. Write a formal letter to your local municipal council.\n\nIn your letter:\n- describe the safety hazards currently facing schoolchildren and residents\n- explain what specific measures the council should implement (e.g. speed bumps, pedestrian lights)\n- request an on-site safety inspection within two weeks.\nWrite 120-180 words."),

    ("informal_letter", "Apology and Invitation to a Friend", 80, 120, 15,
     "You were supposed to meet a close friend last weekend, but you failed to show up without informing them in advance. Write an informal email to your friend.\n\nIn your email:\n- apologize sincerely and explain the unexpected emergency that caused you to miss the meeting\n- express how much you value your friendship\n- invite your friend to dinner or an outing this weekend at your expense.\nWrite 80-120 words."),

    ("essay", "Remote Working vs. Traditional Office Environments", 180, 250, 40,
     "In many countries, working from home has become widespread following recent technological advances. Some people believe that remote working improves productivity and work-life balance, while others argue that traditional office environments are crucial for collaboration and mental health.\n\nDiscuss both views and give your own reasoned opinion.\nWrite at least 180 words."),

    ("essay", "Free Public Transport in Major Megacities", 180, 250, 40,
     "Some urban planners suggest that city governments should make all public transportation—such as buses, trams, and subways—completely free of charge to reduce atmospheric traffic pollution and road congestion.\n\nTo what extent do you agree or disagree with this proposal? Support your position with relevant examples from your knowledge or experience.\nWrite at least 180 words."),

    ("essay", "Preservation of Historic Heritage vs. Modern Infrastructure", 180, 250, 40,
     "In historic cities, valuable ancient buildings and cultural monuments are frequently demolished to make way for modern transport networks, residential skyscrapers, and commercial shopping centers.\n\nDo the advantages of constructing modern infrastructure outweigh the disadvantages of losing architectural heritage?\nDiscuss both sides and present your perspective.\nWrite at least 180 words."),

    ("essay", "Fast Fashion and Environmental Sustainability", 180, 250, 40,
     "The global rise of 'fast fashion'—inexpensive clothing produced rapidly by mass-market retailers in response to the latest trends—has led to unprecedented textile waste and environmental contamination.\n\nWhat are the primary causes of this phenomenon, and what effective measures can consumers and governments take to promote sustainable fashion?\nWrite at least 180 words.")
]


# ==============================================================================
# EXPANDED SPEAKING PROMPTS & C1 MODEL ANSWERS (Prompts 7 to 12)
# ==============================================================================
NEW_SPEAKING_PROMPTS = [
    (1, "Music and Musical Instruments", 15, 45,
     "Answer these questions:\n- What genres of music do you most enjoy listening to, and why?\n- Did you learn to play any musical instrument during your childhood?\n- Do you think music education should be compulsory in primary schools?"),

    (1, "Sports and Healthy Living", 15, 45,
     "Answer these questions:\n- What physical activities or sports do you engage in to stay fit?\n- Do you prefer individual sports or team-oriented athletic games?\n- How has the general attitude toward personal wellness changed in your country?"),

    (2, "Describe a Difficult Decision You Made", 45, 90,
     "Describe an important or difficult decision you made in your life. You should say:\n- what the decision was and when you made it\n- what alternative choices or dilemmas you faced\n- who helped or advised you in making the choice\nand explain why this decision was particularly challenging and what the outcome was."),

    (2, "Describe an Impressive Modern Building You Visited", 45, 90,
     "Describe an impressive modern architectural building that you have visited. You should say:\n- where the building is located\n- what its design and purpose are\n- what interior or exterior features impressed you\nand explain why you found this building particularly noteworthy."),

    (3, "Space Exploration vs. Terrestrial Priorities", 30, 90,
     "Billionaires and governments are currently spending billions of dollars on interplanetary space exploration and lunar missions. Some critics argue that these resources should instead be directed toward resolving acute poverty, climate change, and healthcare crises on Earth.\n\nTo what extent do you agree with this critique? Present your perspective with examples."),

    (3, "Social Media and Modern Journalism", 30, 90,
     "With the rise of citizen journalism on social media platforms, traditional news outlets have lost their monopoly on information dissemination. However, misinformation and algorithmic echo chambers have proliferated.\n\nIn your view, has social media had a predominantly positive or detrimental impact on public awareness and democratic discourse?")
]


NEW_SPEAKING_C1_MODELS = {
    7: {
        "text": "To be completely candid, my musical inclinations are quite eclectic, though I gravitate primarily toward neo-classical compositions and ambient acoustic melodies. What captivates me most is the evocative power of instrumental music, which allows my mind to decompress after an intellectually demanding day. During my formative years, I dabbled briefly in playing the piano, although I must admit I lacked the meticulous discipline required to attain true virtuosity. Regarding compulsory music curricula, I firmly subscribe to the notion that musical training fosters divergent thinking, spatial reasoning, and emotional empathy in young minds, making it an indispensable component of holistic primary education.",
        "collocations": [
            {"phrase": "musical inclinations are quite eclectic", "uz": "musiqiy didim ancha xilma-xil va keng qamrovli"},
            {"phrase": "evocative power of instrumental music", "uz": "cholgʻu musiqasining his-tuygʻularni uygʻotuvchi kuchi"},
            {"phrase": "attain true virtuosity", "uz": "haqiqiy mahorat va yuksak darajaga erishmoq"},
            {"phrase": "fosters divergent thinking", "uz": "nostandart va ijodiy fikrlashni shakllantiradi"}
        ],
        "structure": "Complex conditional & concessive clauses ('although I must admit...', 'What captivates me most is...')."
    },
    8: {
        "text": "When it comes to maintaining physical vitality, I adopt a relatively pragmatic routine centered on high-intensity interval training and regular outdoor jogging. Rather than viewing exercise as an arduous chore, I treat it as an essential psychological sanctuary that sharpens my cognitive resilience. Between individual workouts and competitive team sports, I strongly lean toward individual pursuits because they afford total autonomy over one's schedule and cultivate self-mastery. In recent years across Uzbekistan, there has been a palpable paradigm shift: our younger demographics are eschewing sedentary pastimes in favor of calisthenics parks, marathon participation, and mindful nutritional habits.",
        "collocations": [
            {"phrase": "maintaining physical vitality", "uz": "jismoniy tetiklik va hayotiy quvvatni saqlamoq"},
            {"phrase": "essential psychological sanctuary", "uz": "muhim ruhiy sokinlik va hordiq maskani"},
            {"phrase": "palpable paradigm shift", "uz": "yaqqol sezilarli tub oʻzgarish / burilish"},
            {"phrase": "eschewing sedentary pastimes", "uz": "kamharakat mashgʻulotlardan ongli ravishda voz kechmoq"}
        ],
        "structure": "Inversion and advanced contrasting structures ('Rather than viewing... I treat it as...')."
    },
    9: {
        "text": "The most consequential dilemma I have confronted in recent memory was the decision to pivot my academic trajectory from civil engineering toward computational linguistics. At the time, I was halfway through my undergraduate degree, having invested considerable financial resources and sleepless nights. The crux of the dilemma lay in the friction between conventional career security, which my family prioritized, and my burgeoning passion for natural language processing. I sought counsel from a trusted senior researcher who advised me that navigating temporary uncertainty is far preferable to living with the chronic remorse of unfulfilled curiosity. Ultimately, I took the leap and transferred faculties. Although the transition demanded relentless perseverance to bridge foundational knowledge gaps, it proved to be a transformative milestone that unlocked immense professional satisfaction.",
        "collocations": [
            {"phrase": "most consequential dilemma", "uz": "eng jiddiy va taqdirni belgilovchi tanlov"},
            {"phrase": "pivot my academic trajectory", "uz": "akademik taʼlim yoʻnalishimni tubdan oʻzgartirmoq"},
            {"phrase": "the crux of the dilemma lay in", "uz": "muammoning eng asosiy va nozik nuqtasi ...da edi"},
            {"phrase": "transformative milestone", "uz": "hayotimni butunlay ijobiy tomonga burgan muhim bosqich"}
        ],
        "structure": "Participle clauses ('having invested considerable...', 'navigating temporary uncertainty is...') and high-tier lexical precision."
    },
    10: {
        "text": "An architectural marvel that left an indelible impression on me is the iconic Heydar Aliyev Center situated in Baku, masterminded by the visionary architect Zaha Hadid. What distinguishes this edifice from conventional contemporary skyscrapers is its total rejection of rigid, sharp geometric angles in favor of fluid, wave-like surfaces that seem to rise seamlessly from the surrounding public plaza. The exterior cladding—composed of thousands of custom-engineered composite panels—reflects daylight in subtle iridescent hues. Stepping inside, one is immediately struck by the column-free interior volume, which evokes a sense of boundless spatial liberation. The building is not merely a venue for artistic galas and museum exhibitions; it stands as a testament to the symbiotic fusion of avant-garde mathematics, structural engineering, and aesthetic grace.",
        "collocations": [
            {"phrase": "left an indelible impression", "uz": "oʻchmas va unutilmas taassurot qoldirdi"},
            {"phrase": "total rejection of rigid geometric angles", "uz": "qotib qolgan oʻtkir burchaklardan butunlay voz kechish"},
            {"phrase": "boundless spatial liberation", "uz": "cheksiz fazoviy erkinlik va kenglik hissi"},
            {"phrase": "symbiotic fusion of avant-garde mathematics", "uz": "ilgʻor zamonaviy matematika va sanʼatning uygʻunlashuvi"}
        ],
        "structure": "Cleft sentence emphasis ('What distinguishes this edifice... is...') and sophisticated evocative adjectives."
    },
    11: {
        "text": "While I acknowledge the intuitive moral appeal of demanding that aerospace expenditure be diverted to alleviate immediate earthly hardships, I maintain that framing this as a binary, mutually exclusive dilemma is fundamentally flawed. Historically, the demanding engineering constraints of extraterrestrial exploration have generated profound technological dividends for terrestrial humanity—including photovoltaic solar cells, water purification filtration, satellite climate monitoring, and telemetry that revolutionized modern medical diagnostics. Furthermore, our civilization faces existential atmospheric and ecological risks; mastering interplanetary transport provides an indispensable insurance policy for the preservation of human consciousness. Consequently, the prudent path is not to curtail scientific astrophysics, but rather to eliminate systemic economic waste and inefficient military spending on Earth.",
        "collocations": [
            {"phrase": "binary, mutually exclusive dilemma", "uz": "bir-birini inkor etuvchi qatʼiy ikki tomonlama tanlov"},
            {"phrase": "profound technological dividends", "uz": "jamiyat uchun beqiyos texnologik manfaat va mevalar"},
            {"phrase": "existential atmospheric and ecological risks", "uz": "insoniyat mavjudligiga tahdid soluvchi ekologik xavflar"},
            {"phrase": "indispensable insurance policy", "uz": "eng muhim kafolat va xavfsizlik chorasi"}
        ],
        "structure": "Concessive thesis ('While I acknowledge... I maintain that...'), followed by deductive reasoning and cohesive discourse markers."
    },
    12: {
        "text": "From my vantage point, the democratization of news dissemination through algorithmic social networks represents a double-edged sword that has ultimately aggravated societal polarization. On the positive side, citizen journalism has shattered state-sponsored media monopolies, allowing grassroots whistleblowers to expose corruption and human rights abuses in real time without editorial censorship. Conversely, the underlying advertising business model of digital platforms is predicated on maximizing outrage and sensationalism to capture user engagement. This algorithmic optimization breeds ideological echo chambers, accelerates the proliferation of malicious disinformation, and severely undermines the investigative rigor traditionally safeguarded by professional journalists. Therefore, unless democratic societies establish robust digital literacy standards and platform accountability, the corrosive impact on informed civic discourse will continue to outweigh the democratic benefits.",
        "collocations": [
            {"phrase": "double-edged sword", "uz": "ikki tomonlama xavfli / bir vaqtda foydali va zararli vosita"},
            {"phrase": "grassroots whistleblowers", "uz": "oddiy xalq orasidagi haqiqatni oshkor qiluvchi faollar"},
            {"phrase": "predicated on maximizing outrage", "uz": "gʻazab va shov-shuvni kuchaytirishga asoslangan"},
            {"phrase": "corrosive impact on informed civic discourse", "uz": "sogʻlom va ongli fuqarolik muloqotiga yemiriluvchi zararli taʼsiri"}
        ],
        "structure": "Balanced discursive argument ('From my vantage point...', 'On the positive side... Conversely...', 'Therefore, unless...')."
    }
}
