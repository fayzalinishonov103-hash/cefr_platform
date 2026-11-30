"""Extended CEFR Mock Tests Bank: Reading Mocks 5-8, Listening Mocks 3-4,
plus additional Writing prompts and Speaking prompts with C1 model answers.
All content is original CEFR-style from open educational sources.
"""

def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]

TFNG = [["true", "True"], ["false", "False"], ["ng", "Not Given"]]


# ======================================================================
# READING MOCK TEST 5 (CEFR Multilevel - 35 Questions)
# ======================================================================

READING_MOCK_5_PARTS = [
    (1, 'Part 1: The Aral Sea Ecological Disaster', """Straddling the border between Kazakhstan and Uzbekistan's autonomous republic of Karakalpakstan, the Aral Sea was once the world's fourth largest inland body of water, covering roughly 68,000 square kilometres. Fed by two mighty Central Asian rivers—the Amu Darya and the Syr Darya—the saline lake supported a thriving fishing industry, mild coastal microclimates, and bustling port towns such as Muynak.

Beginning in the 1960s, however, Soviet agricultural planners constructed thousands of kilometres of unlined irrigation canals to divert water from both rivers into the arid plains of Uzbekistan and Turkmenistan. The primary goal was to transform Central Asia into a leading producer of cotton and rice. Deprived of its natural inflow, the Aral Sea began shrinking at an alarming rate. By the early twenty-first century, it had lost nearly ninety percent of its surface area and split into disconnected, hypersaline basins.

The exposed seabed has since become a harsh salt flat known as the Aralkum desert. Fierce seasonal winds sweep across this barren terrain, lifting millions of tonnes of toxic dust contaminated with salt, pesticides, and chemical fertilizers into surrounding communities. Local residents face elevated rates of respiratory disease, anaemia, and kidney disorders, while stranded fishing vessels lie rusting far from any shoreline. In 2005, Kazakhstan completed the Kokaral dam, which stabilized water levels and revived fish stocks in the smaller northern basin. Meanwhile, Uzbekistan has planted hundreds of thousands of hectares of drought-tolerant saxaul trees across the southern seabed to trap shifting sand and curb toxic storms.""", [
        ('gap_fill', 'Read the passage and complete each sentence (1-6) with ONE WORD from the text.', [
            (1, 'Before the 1960s, the Aral Sea was the ______ largest inland body of water on Earth.', None, 'fourth', 'A2'),
            (2, 'Soviet authorities redirected river water through extensive irrigation ______ to farm the surrounding plains.', None, 'canals', 'B1'),
            (3, 'Water from the Amu Darya and Syr Darya rivers was diverted primarily to grow ______ and rice.', None, 'cotton', 'A2'),
            (4, 'As the water retreated, the exposed lakebed turned into a harsh salt flat known as the Aralkum ______.', None, 'desert', 'B1'),
            (5, 'Strong winds lift toxic ______ laden with salt and agricultural chemicals into nearby settlements.', None, 'dust', 'B1'),
            (6, 'Constructed in 2005, the Kokaral ______ helped stabilize water levels and restore northern fisheries.', None, 'dam', 'B1'),
        ]),
    ]),
    (2, 'Part 2: International Volunteer Programs', """A — Carpathian Wildlife Corridor Initiative (Romania)
Volunteers assist field ecologists in monitoring brown bears and Eurasian lynx using motion-triggered trail cameras across Transylvania. Four-week summer placements run in July and August. Participants must be at least 20 years old and fit enough for steep daily mountain hikes, though no prior biology degree is needed because full training is provided on arrival. Shared wooden cabins and vegetarian meals are covered by a €350 program fee (flights excluded).

B — Coastal Mangrove Restoration Corps (Indonesia)
Based in coastal villages in Sulawesi, this six-week program pairs volunteers with marine researchers to plant mangrove saplings and record water salinity. Host-family accommodation, daily meals, and twice-weekly basic Indonesian language lessons are funded by an environmental grant, while participants buy their own airfare. Applicants must submit a medical clearance certificate and hold an intermediate swimming qualification.

C — Andean Digital Heritage Project (Peru)
This eight-week autumn or spring placement involves digitizing fragile seventeenth-century archival manuscripts and photographing historic textiles in rural Cusco museums. Open strictly to graduates or final-year students of history, library science, or archival studies, it requires intermediate Spanish (B1 or higher). Fellows receive a modest monthly living stipend and free shared apartment housing.

D — Sahel Solar Microgrid Volunteers (Senegal)
During intensive three-week winter deployments, teams install off-grid solar panels and battery banks for rural health clinics and primary schools. Candidates must already hold practical electrical engineering or vocational wiring experience. Insulated tools, safety helmets, interpreters, local transport, and guest-house accommodation are supplied by partner NGOs.""", [
        ('match', 'Read the four program descriptions (A-D) and match each question (7-14) to the correct program.', [
            (7, 'Which program requires applicants to hold intermediate proficiency in a foreign language before applying?', [['A', 'A — Carpathian Wildlife Corridor Initiative (Romania)'], ['B', 'B — Coastal Mangrove Restoration Corps (Indonesia)'], ['C', 'C — Andean Digital Heritage Project (Peru)'], ['D', 'D — Sahel Solar Microgrid Volunteers (Senegal)']], 'C', 'B1'),
            (8, 'Which program provides volunteers with a monthly living allowance during their placement?', [['A', 'A — Carpathian Wildlife Corridor Initiative (Romania)'], ['B', 'B — Coastal Mangrove Restoration Corps (Indonesia)'], ['C', 'C — Andean Digital Heritage Project (Peru)'], ['D', 'D — Sahel Solar Microgrid Volunteers (Senegal)']], 'C', 'B2'),
            (9, 'Which program requires proof of both medical clearance and swimming competence?', [['A', 'A — Carpathian Wildlife Corridor Initiative (Romania)'], ['B', 'B — Coastal Mangrove Restoration Corps (Indonesia)'], ['C', 'C — Andean Digital Heritage Project (Peru)'], ['D', 'D — Sahel Solar Microgrid Volunteers (Senegal)']], 'B', 'B1'),
            (10, 'Which program welcomes participants who have no academic qualifications in the relevant scientific field?', [['A', 'A — Carpathian Wildlife Corridor Initiative (Romania)'], ['B', 'B — Coastal Mangrove Restoration Corps (Indonesia)'], ['C', 'C — Andean Digital Heritage Project (Peru)'], ['D', 'D — Sahel Solar Microgrid Volunteers (Senegal)']], 'A', 'B1'),
            (11, 'Which program includes regular language instruction as part of the volunteer experience?', [['A', 'A — Carpathian Wildlife Corridor Initiative (Romania)'], ['B', 'B — Coastal Mangrove Restoration Corps (Indonesia)'], ['C', 'C — Andean Digital Heritage Project (Peru)'], ['D', 'D — Sahel Solar Microgrid Volunteers (Senegal)']], 'B', 'B1'),
            (12, 'Which program has the shortest overall placement duration?', [['A', 'A — Carpathian Wildlife Corridor Initiative (Romania)'], ['B', 'B — Coastal Mangrove Restoration Corps (Indonesia)'], ['C', 'C — Andean Digital Heritage Project (Peru)'], ['D', 'D — Sahel Solar Microgrid Volunteers (Senegal)']], 'D', 'A2'),
            (13, 'Which program asks candidates to possess hands-on technical or trade skills before arriving?', [['A', 'A — Carpathian Wildlife Corridor Initiative (Romania)'], ['B', 'B — Coastal Mangrove Restoration Corps (Indonesia)'], ['C', 'C — Andean Digital Heritage Project (Peru)'], ['D', 'D — Sahel Solar Microgrid Volunteers (Senegal)']], 'D', 'B2'),
            (14, 'Which program charges volunteers a fixed fee to cover their accommodation and meals?', [['A', 'A — Carpathian Wildlife Corridor Initiative (Romania)'], ['B', 'B — Coastal Mangrove Restoration Corps (Indonesia)'], ['C', 'C — Andean Digital Heritage Project (Peru)'], ['D', 'D — Sahel Solar Microgrid Volunteers (Senegal)']], 'A', 'B2'),
        ]),
    ]),
    (3, 'Part 3: Microplastic Pollution', """I. Microplastics—synthetic polymer fragments measuring less than five millimetres across—have now been detected from the deepest ocean trenches to remote Alpine glaciers. Originating both from manufactured cosmetic microbeads and the gradual breakdown of larger bottles, packaging, and fishing nets, these resilient particles persist in natural environments for centuries.

II. Within marine habitats, zooplankton and filter-feeding shellfish frequently ingest microscopic plastic fibres, mistaking them for organic food. As larger predatory fish and seabirds consume contaminated prey, both the plastic fragments and toxic industrial chemicals attached to their surfaces accumulate at higher levels of the aquatic food chain.

III. Recent sampling confirms that microplastics are not restricted to rivers and oceans. Abrasion from vehicle tyres on motorways and synthetic fibres shed during domestic laundry enter farmland soils via treated sewage sludge, while lighter particles become airborne and travel thousands of kilometres on wind currents before settling in rainfall.

IV. Controlled laboratory experiments demonstrate that ingested nanoplastics can cross intestinal walls in marine animals, provoking cellular stress and tissue inflammation. Nevertheless, medical researchers emphasize that proving direct, long-term causal harm in human populations remains difficult because virtually every modern citizen experiences baseline exposure.

V. Several governments have outlawed rinse-off personal care products containing plastic microbeads, and appliance engineers are testing built-in washing-machine traps to capture synthetic lint. Yet environmental economists warn that voluntary corporate packaging pledges rarely slow overall global plastic manufacturing.

VI. Moving beyond physical filtration, biotechnologists are cultivating specialized bacteria and fungal enzymes capable of breaking tough polymer bonds into harmless compounds. Scaling these biological treatments safely from laboratory flasks to municipal wastewater facilities represents the next major engineering challenge.""", [
        ('heading', 'Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.', [
            (15, 'Choose the most suitable heading for Paragraph I.', [['A', 'A. Evidence of cellular harm and gaps in human data'], ['B', 'B. Land-based sources and atmospheric transport'], ['C', 'C. Biological methods for breaking down persistent polymers'], ['D', 'D. Why recycling programmes have completely failed'], ['E', 'E. Transferring contaminants along aquatic food chains'], ['F', 'F. Global distribution and origins of microscopic plastic debris'], ['G', 'G. Economic benefits of synthetic clothing production'], ['H', 'H. Regulatory bans and technological filtering efforts']], 'F', 'B1'),
            (16, 'Choose the most suitable heading for Paragraph II.', [['A', 'A. Evidence of cellular harm and gaps in human data'], ['B', 'B. Land-based sources and atmospheric transport'], ['C', 'C. Biological methods for breaking down persistent polymers'], ['D', 'D. Why recycling programmes have completely failed'], ['E', 'E. Transferring contaminants along aquatic food chains'], ['F', 'F. Global distribution and origins of microscopic plastic debris'], ['G', 'G. Economic benefits of synthetic clothing production'], ['H', 'H. Regulatory bans and technological filtering efforts']], 'E', 'B2'),
            (17, 'Choose the most suitable heading for Paragraph III.', [['A', 'A. Evidence of cellular harm and gaps in human data'], ['B', 'B. Land-based sources and atmospheric transport'], ['C', 'C. Biological methods for breaking down persistent polymers'], ['D', 'D. Why recycling programmes have completely failed'], ['E', 'E. Transferring contaminants along aquatic food chains'], ['F', 'F. Global distribution and origins of microscopic plastic debris'], ['G', 'G. Economic benefits of synthetic clothing production'], ['H', 'H. Regulatory bans and technological filtering efforts']], 'B', 'B2'),
            (18, 'Choose the most suitable heading for Paragraph IV.', [['A', 'A. Evidence of cellular harm and gaps in human data'], ['B', 'B. Land-based sources and atmospheric transport'], ['C', 'C. Biological methods for breaking down persistent polymers'], ['D', 'D. Why recycling programmes have completely failed'], ['E', 'E. Transferring contaminants along aquatic food chains'], ['F', 'F. Global distribution and origins of microscopic plastic debris'], ['G', 'G. Economic benefits of synthetic clothing production'], ['H', 'H. Regulatory bans and technological filtering efforts']], 'A', 'C1'),
            (19, 'Choose the most suitable heading for Paragraph V.', [['A', 'A. Evidence of cellular harm and gaps in human data'], ['B', 'B. Land-based sources and atmospheric transport'], ['C', 'C. Biological methods for breaking down persistent polymers'], ['D', 'D. Why recycling programmes have completely failed'], ['E', 'E. Transferring contaminants along aquatic food chains'], ['F', 'F. Global distribution and origins of microscopic plastic debris'], ['G', 'G. Economic benefits of synthetic clothing production'], ['H', 'H. Regulatory bans and technological filtering efforts']], 'H', 'B2'),
            (20, 'Choose the most suitable heading for Paragraph VI.', [['A', 'A. Evidence of cellular harm and gaps in human data'], ['B', 'B. Land-based sources and atmospheric transport'], ['C', 'C. Biological methods for breaking down persistent polymers'], ['D', 'D. Why recycling programmes have completely failed'], ['E', 'E. Transferring contaminants along aquatic food chains'], ['F', 'F. Global distribution and origins of microscopic plastic debris'], ['G', 'G. Economic benefits of synthetic clothing production'], ['H', 'H. Regulatory bans and technological filtering efforts']], 'C', 'C1'),
        ]),
    ]),
    (4, 'Part 4: The Neuroscience of Music', """Whereas spoken language relies predominantly on left-hemisphere networks in most right-handed adults, listening to music recruits a remarkably distributed bilateral circuitry across the human brain. Neuroimaging studies reveal simultaneous engagement of the auditory cortex, motor planning areas, the cerebellum, and deep limbic structures linked to emotion and memory. Even when a listener sits completely still, rhythmic patterns stimulate premotor regions as if the body were preparing to move in time with the beat.

Music's capacity to trigger intense pleasure stems from its interaction with ancient dopamine reward pathways. Functional MRI experiments demonstrate that when listeners anticipate a favourite harmonic resolution or rhythmic drop, dopamine is released in the caudate nucleus moments before the emotional peak. During the climax itself, dopamine surges within the nucleus accumbens, showing that musical enjoyment depends on an interplay between predictive expectation and surprise.

Long-term musical practice also illustrates experience-dependent neuroplasticity. Adults who began intensive instrument training before age seven typically display a thicker corpus callosum—the dense nerve bundle connecting the two cerebral hemispheres—alongside expanded motor-cortex maps dedicated to fine finger control. Researchers nonetheless caution that brain scans alone cannot separate innate predisposition from thousands of hours of deliberate rehearsal.

These neural overlaps carry tangible clinical benefits. In Melodic Intonation Therapy, stroke survivors who have lost fluent speech due to left-hemisphere damage learn to intone short everyday phrases along simple melodies, recruiting intact right-hemisphere networks to rebuild verbal communication. Similarly, individuals born with congenital amusia—difficulty distinguishing musical pitch—often retain normal emotional sensitivity to rhythm and vocal tone, underscoring the brain's modular yet resilient organization.""", [
        ('mcq', 'Choose the correct answer based on the text.', [
            (21, 'According to the passage, how does brain activity during music listening differ from typical speech processing?', abc('It engages interconnected areas across both cerebral hemispheres rather than mainly the left.', 'It bypasses the auditory cortex completely and relies solely on the limbic system.', 'It activates only the cerebellum when the listener sits completely motionless.'), 'a', 'B2'),
            (22, "What occurs in the brain's reward circuitry when a listener expects a musical climax?", abc('Dopamine secretion pauses until the entire piece of music has finished.', 'Dopamine is released in one striatal region before the peak and another during it.', 'The caudate nucleus blocks emotional signals coming from the nucleus accumbens.'), 'b', 'C1'),
            (23, 'Why does the author cite structural differences in the corpus callosum of early-trained musicians?', abc('To prove that musical aptitude is purely inherited before birth.', 'To argue that starting an instrument after age seven produces no cognitive benefit.', 'To illustrate how sustained training can physically reshape neural pathways.'), 'c', 'B2'),
            (24, 'How does Melodic Intonation Therapy help certain stroke survivors recover speech?', abc('By using sung melodies to recruit undamaged right-hemisphere networks.', 'By surgically repairing damaged neurons within the left auditory cortex.', 'By replacing spoken sentences permanently with written musical notation.'), 'a', 'C1'),
        ]),
        ('tfng', 'Do the statements agree with the information in the text? True, False or Not Given.', [
            (25, 'In most right-handed adults, spoken language processing is mainly concentrated in the left hemisphere.', TFNG, 'true', 'B2'),
            (26, 'Intensive musical training started prior to age seven is associated with expanded brain regions controlling finger movement.', TFNG, 'true', 'B2'),
            (27, 'People born with congenital amusia are incapable of reacting emotionally to rhythm.', TFNG, 'false', 'B2'),
            (28, 'Melodic Intonation Therapy is significantly more expensive than conventional hospital speech therapy.', TFNG, 'ng', 'C1'),
            (29, 'Neuroimaging studies alone have proven that exceptional musical skill comes solely from genetic inheritance.', TFNG, 'false', 'C1'),
        ]),
    ]),
    (5, 'Part 5: The Universal Basic Income Debate', """Universal Basic Income (UBI)—a regular, unconditional cash payment granted by the state to every adult citizen regardless of employment or personal wealth—has moved from fringe economic theory to mainstream policy debate. Proponents envisage UBI either replacing or streamlining complex means-tested welfare systems, arguing that universal payouts eliminate intrusive eligibility checks and stigmatization while preparing societies for artificial-intelligence automation and unstable gig-economy work.

A central theoretical advantage of UBI is dismantling the so-called 'welfare trap'. Under conventional targeted assistance, low-income recipients often forfeit housing or unemployment benefits the moment they accept modest part-time wages, creating an effective marginal penalty that discourages entry into formal work. Because a basic income remains intact as earnings rise, supporters argue it preserves clear financial incentives to seek paid employment or launch small enterprises.

Empirical field trials offer nuanced, if partial, reassurance. Finland's two-year experiment (2017–2018), which paid €560 monthly to 2,000 unemployed citizens, recorded slightly higher employment rates alongside marked gains in mental well-being and trust in institutions. Comparable long-term cash transfer studies in rural Kenya reported negligible declines in adult working hours while stimulating livestock purchases, school attendance, and household resilience.

Skeptical economists, however, raise formidable fiscal and structural objections. Financing a genuinely livable payout for every resident would demand steep income or consumption taxes. If governments abolish existing targeted support—such as disability stipends or subsidized childcare—to fund a flat universal grant, the most disadvantaged households could end up worse off. Critics further stress that temporary, localized trials cannot reveal macroeconomic consequences—such as nationwide wage bargaining shifts or consumer price inflation—that would emerge only under a permanent, universal system.""", [
        ('mcq', 'Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.', [
            (30, 'What primarily distinguishes Universal Basic Income from traditional means-tested welfare?', abc('It is restricted exclusively to factory workers displaced by artificial intelligence.', 'It is paid unconditionally to every adult citizen regardless of income or assets.', 'It may only be spent on housing rent, healthcare bills, or educational tuition.'), 'b', 'B2'),
            (31, "According to supporters, what is the 'welfare trap' that UBI is intended to remove?", abc('A rule whereby accepting low-paid work causes recipients to lose state support.', 'A legal penalty applied to gig-economy workers who open private businesses.', 'Rising bureaucratic costs caused by universal tax collection.'), 'a', 'C1'),
            (32, 'What did the field experiments in Finland and rural Kenya generally suggest about work behaviour?', abc('Most participants permanently abandoned paid employment once payments began.', 'Local school attendance dropped sharply in regions receiving cash grants.', 'Adult working hours barely fell while psychological well-being improved.'), 'c', 'B2'),
            (33, 'Why do skeptical economists warn that replacing targeted aid with a flat universal payout could harm disadvantaged groups?', abc('Disabled residents would legally be excluded from applying for full-time employment.', 'Eliminating specialized programs such as disability or childcare support could reduce their net aid.', 'Rural citizens would receive substantially lower payouts than urban residents.'), 'b', 'C1'),
            (34, 'Why do critics view small-scale, time-limited trials as insufficient evidence for national UBI policy?', abc('Short local experiments cannot capture economy-wide effects like inflation or wage shifts.', 'Trial participants seldom disclose accurate household spending figures to researchers.', 'The Finnish and Kenyan experiments lasted less than three months each.'), 'a', 'C1'),
            (35, "Which statement best describes the author's overall approach to Universal Basic Income?", abc('Dismissive of non-European cash transfer studies as methodologically flawed.', 'Enthusiastically advocating immediate worldwide adoption regardless of tax costs.', 'Balanced and analytical, weighing trial findings against fiscal and macroeconomic risks.'), 'c', 'C1'),
        ]),
    ]),
]


# ======================================================================
# READING MOCK TEST 6 (CEFR Multilevel - 35 Questions)
# ======================================================================

READING_MOCK_6_PARTS = [
    (1, 'Part 1: Bukhara Caravanserais on the Silk Road', """Positioned along the transcontinental Silk Road in present-day Uzbekistan, the oasis city of Bukhara thrived for centuries as a cosmopolitan crossroads of long-distance commerce, scholarship, and fine craftsmanship. Because caravans crossed unforgiving deserts and lofty mountain passes, local rulers and wealthy patrons financed dozens of fortified roadside inns—known as caravanserais—to provide secure shelter for travelling merchants, pack animals, and precious cargo.

Most of Bukhara's historic caravanserais followed an inward-facing rectangular courtyard plan enclosed by thick two-storey brick walls. Ground-floor vaults served simultaneously as stables for camels and horses and as cool, lockable warehouses for silk, spices, carpets, and Chinese porcelain. Meanwhile, simple upper-floor rooms offered quiet sleeping quarters for weary guests. A single monumental entrance gate was barred at dusk to guard against bandits, while an interior well or stone basin supplied fresh water for both people and beasts.

Beyond physical protection, these bustling complexes operated as informal diplomatic and financial exchanges where brokers negotiated credit, weighed silver coins, and traded political intelligence from Persia, India, and China. Although several buildings suffered neglect during the nineteenth and early twentieth centuries, notable examples—including the sixteenth-century Sayfiddin and Abdullah Khan caravanserais—have been carefully restored and now house traditional craft workshops, art galleries, and heritage museums.""", [
        ('gap_fill', 'Read the passage and complete each sentence (1-6) with ONE WORD from the text.', [
            (1, 'Fortified roadside inns in Bukhara offered secure accommodation for travelling ______, pack animals, and valuable cargo.', None, 'merchants', 'A2'),
            (2, 'Most surviving caravanserais were arranged around an open rectangular ______ surrounded by two-storey brick walls.', None, 'courtyard', 'B1'),
            (3, 'Ground-floor chambers functioned both as stables and as lockable ______ for storing silk, porcelain, and spices.', None, 'warehouses', 'B1'),
            (4, "At dusk, guards barred the building's single massive entrance ______ to protect valuables from bandits.", None, 'gate', 'A2'),
            (5, 'An interior well or stone basin supplied guests and animals with fresh ______.', None, 'water', 'A2'),
            (6, 'Historic sixteenth-century inns such as the Abdullah Khan caravanserai have been ______ and converted into workshops and museums.', None, 'restored', 'B1'),
        ]),
    ]),
    (2, 'Part 2: Academic and Scholarship Programs', """A — Central Asian Digital Humanities Fellowship
Hosted by the Tashkent Institute of Cultural Studies, this ten-month residential fellowship supports Master's and PhD researchers applying GIS mapping or 3D scanning to historic manuscripts and monuments. It covers return airfare, tuition, and a $1,200 monthly stipend. Candidates under age 35 of any nationality must submit two academic reference letters and a 1,500-word research proposal.

B — Nordic Clean Energy Undergraduate Scholarship
Oslo Polytechnic University awards full three-year tuition waivers to top secondary school graduates entering its Bachelor's degree in Renewable Engineering. Applicants must provide IELTS 6.5 (minimum 6.0 per band) and prove sufficient personal savings to pay for housing and meals in Norway. Priority is given to national science or mathematics olympiad medallists.

C — Mediterranean Marine Policy Summer Academy
Held each July at the University of Split in Croatia, this two-week seminar trains environmental lawyers, civil servants, and graduate researchers in coastal governance. Tuition and on-campus dormitory rooms are provided free, though participants fund their own travel. Completing the group policy simulation earns an accredited 6-ECTS academic certificate.

D — Global Public Health Clinical Exchange
Coordinated by the Geneva Medical Consortium, this six-month clinical rotation for licensed medical residents and final-year nursing students splits time between Swiss university hospitals and partner clinics in East Africa. Verified proficiency in both English and French is mandatory. Health insurance, shared lodging, and regional travel grants are included.""", [
        ('match', 'Read the four program descriptions (A-D) and match each question (7-14) to the correct program.', [
            (7, 'Which program is open specifically to school leavers beginning an undergraduate degree?', [['A', 'A — Central Asian Digital Humanities Fellowship'], ['B', 'B — Nordic Clean Energy Undergraduate Scholarship'], ['C', 'C — Mediterranean Marine Policy Summer Academy'], ['D', 'D — Global Public Health Clinical Exchange']], 'B', 'B1'),
            (8, 'Which program demands verified fluency in two international languages?', [['A', 'A — Central Asian Digital Humanities Fellowship'], ['B', 'B — Nordic Clean Energy Undergraduate Scholarship'], ['C', 'C — Mediterranean Marine Policy Summer Academy'], ['D', 'D — Global Public Health Clinical Exchange']], 'D', 'B1'),
            (9, 'Which program requires recipients to cover their own daily living expenses despite receiving a full tuition waiver?', [['A', 'A — Central Asian Digital Humanities Fellowship'], ['B', 'B — Nordic Clean Energy Undergraduate Scholarship'], ['C', 'C — Mediterranean Marine Policy Summer Academy'], ['D', 'D — Global Public Health Clinical Exchange']], 'B', 'B2'),
            (10, 'Which program restricts eligibility to candidates below a specified age limit?', [['A', 'A — Central Asian Digital Humanities Fellowship'], ['B', 'B — Nordic Clean Energy Undergraduate Scholarship'], ['C', 'C — Mediterranean Marine Policy Summer Academy'], ['D', 'D — Global Public Health Clinical Exchange']], 'A', 'B1'),
            (11, 'Which program involves working in healthcare institutions across two different continents?', [['A', 'A — Central Asian Digital Humanities Fellowship'], ['B', 'B — Nordic Clean Energy Undergraduate Scholarship'], ['C', 'C — Mediterranean Marine Policy Summer Academy'], ['D', 'D — Global Public Health Clinical Exchange']], 'D', 'B2'),
            (12, 'Which program lasts for the shortest duration and awards university credit upon completion?', [['A', 'A — Central Asian Digital Humanities Fellowship'], ['B', 'B — Nordic Clean Energy Undergraduate Scholarship'], ['C', 'C — Mediterranean Marine Policy Summer Academy'], ['D', 'D — Global Public Health Clinical Exchange']], 'C', 'B2'),
            (13, 'Which program asks candidates to submit a detailed study proposal alongside academic references?', [['A', 'A — Central Asian Digital Humanities Fellowship'], ['B', 'B — Nordic Clean Energy Undergraduate Scholarship'], ['C', 'C — Mediterranean Marine Policy Summer Academy'], ['D', 'D — Global Public Health Clinical Exchange']], 'A', 'B2'),
            (14, 'Which program offers free campus lodging while requiring participants to pay for their own travel to the venue?', [['A', 'A — Central Asian Digital Humanities Fellowship'], ['B', 'B — Nordic Clean Energy Undergraduate Scholarship'], ['C', 'C — Mediterranean Marine Policy Summer Academy'], ['D', 'D — Global Public Health Clinical Exchange']], 'C', 'B2'),
        ]),
    ]),
    (3, 'Part 3: Vertical Farming Technology', """I. Vertical farming cultivates crops indoors on stacked vertical racks inside converted warehouses, shipping containers, or multi-storey towers. By growing upwards rather than outwards, commercial indoor facilities can yield ten to twenty times more leafy produce per square metre of ground space than conventional open-field agriculture.

II. Rather than planting in soil, vertical farms employ hydroponics—suspending plant roots in mineral-rich water—or aeroponics, which mists exposed roots with nutrient droplets. Because unused moisture is captured and recirculated through closed loops, these techniques require up to 95 percent less freshwater than traditional field irrigation.

III. Deprived of natural sunlight, growers install energy-saving LED panels calibrated to narrow red and blue wavelengths that drive photosynthesis efficiently. Automated sensors continuously adjust ambient temperature, humidity, and carbon dioxide concentration, guaranteeing predictable year-round harvests unaffected by droughts, frosts, or severe storms.

IV. Sealed indoor chambers physically block crop pests and fungal spores, eliminating the need for synthetic chemical pesticides. Locating farms directly inside urban districts also shortens refrigerated supply chains, allowing supermarkets to receive freshly harvested greens within hours while cutting transit spoilage.

V. Despite impressive resource efficiency, vertical farms face formidable startup capital and electricity bills from round-the-clock lighting and climate control. Consequently, most facilities remain profitable only for fast-maturing, high-value herbs and salad leaves rather than energy-dense staple grains such as wheat, maize, or rice.

VI. To improve long-term viability, engineers are integrating indoor farms with rooftop solar arrays, industrial waste-heat recovery, and computer-vision algorithms that detect early plant stress. Analysts expect these cost-cutting advances to broaden viable indoor crops to include berries and dwarf vegetables.""", [
        ('heading', 'Read paragraphs I-VI and choose the most suitable heading (A-H) for each paragraph (15-20). There are two extra headings you do not need.', [
            (15, 'Choose the most suitable heading for Paragraph I.', [['A', 'A. Controlled environments replacing sunlight and weather'], ['B', 'B. Financial barriers and restrictions on suitable crop types'], ['C', 'C. Maximizing harvest density through multi-tiered architecture'], ['D', 'D. Government bans on urban warehouse construction'], ['E', 'E. Water-saving techniques that eliminate soil'], ['F', 'F. Future innovations aimed at lowering operational expenses'], ['G', 'G. Chemical-free pest protection and shorter transport routes'], ['H', 'H. Replacing global wheat exports with indoor farming by 2030']], 'C', 'B1'),
            (16, 'Choose the most suitable heading for Paragraph II.', [['A', 'A. Controlled environments replacing sunlight and weather'], ['B', 'B. Financial barriers and restrictions on suitable crop types'], ['C', 'C. Maximizing harvest density through multi-tiered architecture'], ['D', 'D. Government bans on urban warehouse construction'], ['E', 'E. Water-saving techniques that eliminate soil'], ['F', 'F. Future innovations aimed at lowering operational expenses'], ['G', 'G. Chemical-free pest protection and shorter transport routes'], ['H', 'H. Replacing global wheat exports with indoor farming by 2030']], 'E', 'B2'),
            (17, 'Choose the most suitable heading for Paragraph III.', [['A', 'A. Controlled environments replacing sunlight and weather'], ['B', 'B. Financial barriers and restrictions on suitable crop types'], ['C', 'C. Maximizing harvest density through multi-tiered architecture'], ['D', 'D. Government bans on urban warehouse construction'], ['E', 'E. Water-saving techniques that eliminate soil'], ['F', 'F. Future innovations aimed at lowering operational expenses'], ['G', 'G. Chemical-free pest protection and shorter transport routes'], ['H', 'H. Replacing global wheat exports with indoor farming by 2030']], 'A', 'B2'),
            (18, 'Choose the most suitable heading for Paragraph IV.', [['A', 'A. Controlled environments replacing sunlight and weather'], ['B', 'B. Financial barriers and restrictions on suitable crop types'], ['C', 'C. Maximizing harvest density through multi-tiered architecture'], ['D', 'D. Government bans on urban warehouse construction'], ['E', 'E. Water-saving techniques that eliminate soil'], ['F', 'F. Future innovations aimed at lowering operational expenses'], ['G', 'G. Chemical-free pest protection and shorter transport routes'], ['H', 'H. Replacing global wheat exports with indoor farming by 2030']], 'G', 'B2'),
            (19, 'Choose the most suitable heading for Paragraph V.', [['A', 'A. Controlled environments replacing sunlight and weather'], ['B', 'B. Financial barriers and restrictions on suitable crop types'], ['C', 'C. Maximizing harvest density through multi-tiered architecture'], ['D', 'D. Government bans on urban warehouse construction'], ['E', 'E. Water-saving techniques that eliminate soil'], ['F', 'F. Future innovations aimed at lowering operational expenses'], ['G', 'G. Chemical-free pest protection and shorter transport routes'], ['H', 'H. Replacing global wheat exports with indoor farming by 2030']], 'B', 'B2'),
            (20, 'Choose the most suitable heading for Paragraph VI.', [['A', 'A. Controlled environments replacing sunlight and weather'], ['B', 'B. Financial barriers and restrictions on suitable crop types'], ['C', 'C. Maximizing harvest density through multi-tiered architecture'], ['D', 'D. Government bans on urban warehouse construction'], ['E', 'E. Water-saving techniques that eliminate soil'], ['F', 'F. Future innovations aimed at lowering operational expenses'], ['G', 'G. Chemical-free pest protection and shorter transport routes'], ['H', 'H. Replacing global wheat exports with indoor farming by 2030']], 'F', 'C1'),
        ]),
    ]),
    (4, 'Part 4: The Psychology of Procrastination', """Contrary to the popular stereotype that procrastination reflects sheer laziness or weak calendar-management skills, contemporary psychologists define it as the voluntary, irrational delay of an intended action despite expecting to be worse off for waiting. Far from being a scheduling flaw, chronic procrastination stems primarily from difficulties in emotion regulation. When a demanding assignment evokes boredom, self-doubt, or fear of failure, the brain's threat-detection hub—the amygdala—signals discomfort, urging the individual to pursue immediate mood repair through effortless distractions.

Behavioural economists link this avoidance cycle to 'present bias'—our tendency to prioritize short-term comfort over future rewards. Brain-imaging studies indicate that people frequently process thoughts about their 'future self' using neural patterns resembling those reserved for complete strangers. Consequently, postponing an unpleasant report feels like passing a burden onto someone else tomorrow while enjoying relief today.

Longitudinal research following university cohorts exposes the hidden cost of habitual delay. Although chronic procrastinators report lower stress levels early in a semester, they accumulate markedly higher anxiety, disrupted sleep, and lower final grades as deadlines converge. Those who insist they 'perform better under pressure' typically mistake a last-minute rush of adrenaline for superior work quality.

Because the root problem is emotional rather than organizational, rigid to-do lists rarely break entrenched habits alone. Clinical interventions instead recommend dividing overwhelming tasks into tiny, non-threatening first steps and adopting self-compassion after slip-ups. Remarkably, harsh self-criticism backfires: elevating guilt intensifies negative feelings toward the task, perpetuating the very avoidance cycle a person hopes to end.""", [
        ('mcq', 'Choose the correct answer based on the text.', [
            (21, 'How do contemporary psychologists primarily explain chronic procrastination?', abc('As a simple inability to record deadlines accurately on a calendar.', 'As an emotion-regulation strategy used to escape uncomfortable task feelings.', 'As a harmless habit adopted deliberately by creative university students.'), 'b', 'B2'),
            (22, "What does brain-imaging research on 'present bias' suggest about how people view their future selves?", abc('They treat their future selves similarly to strangers who will handle the discomfort.', "They consistently overestimate how easy tomorrow's assignments will become.", 'They experience immediate physical pain whenever they imagine future deadlines.'), 'a', 'C1'),
            (23, 'What did semester-long studies of university students reveal about habitual procrastinators?', abc('They maintained low anxiety from the start of the semester through final exams.', 'Last-minute adrenaline bursts reliably improved the quality of their essays.', 'Early stress relief was followed by poorer sleep, higher anxiety, and lower grades.'), 'c', 'B2'),
            (24, 'Why does the passage advise against harsh self-criticism when attempting to stop procrastinating?', abc('It heightens negative emotions, strengthening the urge to keep avoiding the task.', 'It makes students abandon rigid schedules in favour of spontaneous work.', 'It prevents the amygdala from recognizing genuine academic deadlines.'), 'a', 'C1'),
        ]),
        ('tfng', 'Do the statements agree with the information in the text? True, False or Not Given.', [
            (25, 'Psychologists classify procrastination as a voluntary delay made even when negative outcomes are anticipated.', TFNG, 'true', 'B2'),
            (26, 'Assignments associated with boredom or fear of failure can trigger threat signals in the amygdala.', TFNG, 'true', 'B2'),
            (27, 'Longitudinal evidence confirms that procrastinators usually produce higher-quality essays when rushing under pressure.', TFNG, 'false', 'C1'),
            (28, 'Brain scans show that habitual procrastinators are born with a permanently smaller amygdala than punctual peers.', TFNG, 'ng', 'C1'),
            (29, 'Most European universities now provide compulsory mindfulness workshops to reduce student procrastination.', TFNG, 'ng', 'B2'),
        ]),
    ]),
    (5, 'Part 5: Ethics of AI Facial Recognition', """Automated facial recognition software compares live or recorded video feeds against vast biometric databases within milliseconds, powering applications from smartphone authentication and airport border gates to criminal suspect identification. Yet as deployment has accelerated across both public and private sectors, researchers and legal scholars have raised urgent questions concerning accuracy, civil liberties, and democratic accountability.

Independent audits of leading commercial face-analysis algorithms uncovered glaring demographic disparities. While error rates on light-skinned male faces remained below one percent, misidentification rates for darker-skinned women exceeded thirty percent in several benchmarks. Computer scientists traced much of this gap to skewed training datasets populated overwhelmingly with lighter-skinned male portraits, leading to unjust false arrests when police treated imperfect algorithmic matches as decisive evidence.

Even if technical bias were eliminated entirely, privacy advocates warn that ubiquitous real-time scanning in public squares erodes the long-standing expectation of urban anonymity. Knowing that every movement through a city centre could be logged automatically produces a 'chilling effect', deterring citizens from attending peaceful demonstrations or visiting sensitive civic institutions.

Global regulation remains sharply divided. The European Union's AI Act severely restricts real-time biometric surveillance in publicly accessible spaces, permitting narrow exceptions only for locating missing persons or preventing imminent terrorist attacks. Meanwhile, several United States municipalities have prohibited police agencies from using facial recognition altogether, even as other nations expand integrated smart-city camera grids. While engineers emphasize that diverse training sets improve classification fairness, ethicists insist technical fixes cannot settle deeper political questions about citizen consent and institutional power.""", [
        ('mcq', 'Read the passage carefully and choose the correct answer (a, b, or c) for questions 30-35.', [
            (30, 'According to the passage, why did leading commercial facial recognition algorithms misidentify darker-skinned women far more frequently?', abc('Police street cameras were intentionally angled away from female pedestrians.', 'Biometric databases automatically deleted records after several milliseconds.', 'Training datasets disproportionately contained images of lighter-skinned men.'), 'c', 'B2'),
            (31, "What does the 'chilling effect' described in the third paragraph refer to?", abc('Outdoor camera hardware slowing down in freezing winter temperatures.', 'Citizens avoiding public protests or civic spaces out of fear of automated tracking.', 'Law-enforcement agencies halting software upgrades due to public lawsuits.'), 'b', 'C1'),
            (32, 'Why do privacy advocates oppose ubiquitous facial scanning even if technical accuracy improves?', abc('Highly accurate scanning still threatens public anonymity and freedom of assembly.', 'Accurate biometric models require users to disable smartphone locks.', 'Improved algorithms cannot operate at international airport border checkpoints.'), 'a', 'B2'),
            (33, "How does the European Union's AI Act regulate real-time biometric surveillance in public spaces?", abc('It bans every use of facial recognition, including unlocking personal smartphones.', 'It strictly limits deployment to narrow emergencies such as missing persons or terrorist threats.', 'It requires all member municipalities to install unified smart-city camera grids.'), 'b', 'C1'),
            (34, 'What limitation do ethicists highlight regarding efforts to diversify facial-recognition training datasets?', abc('Balancing datasets makes it impossible to detect missing individuals quickly.', 'Once demographic error gaps close, public consent becomes legally unnecessary.', 'Better accuracy leaves fundamental questions of consent and institutional power unresolved.'), 'c', 'C1'),
            (35, 'Which sentence best summarizes the central argument of the passage?', abc('Municipal bans in the United States have permanently stopped biometric AI research.', 'Facial recognition will soon replace human border officers at every international airport.', 'Facial recognition presents intertwined challenges of algorithmic bias, privacy rights, and legal governance.'), 'c', 'C1'),
        ]),
    ]),
]


# ======================================================================
# READING MOCK TEST 7 (CEFR Multilevel - 35 Questions)
# ======================================================================

READING_MOCK_7_PARTS = [
    (1, 'Part 1: Gap Fill', """Registan Square stands at the historic heart of Samarkand, Uzbekistan, and is famous (1) ______ its three monumental madrasahs framing a spacious stone plaza. During the Timurid period, the square functioned as a bustling commercial and civic center where royal decrees were proclaimed and caravans gathered along the Silk Road. In the fifteenth (2) ______, the astronomer-ruler Ulugh Beg commissioned the earliest surviving madrasah on the western side, featuring a towering entrance portal decorated with cobalt-blue glazed tiles and intricate geometric star patterns. Two hundred years later, Samarkand's governor Yalangtush Bakhodur constructed the Sher-Dor Madrasah directly opposite, (3) ______ mirrors the proportions of Ulugh Beg's facade while displaying striking mosaic depictions of striped tigers beneath rising suns. Completed in 1660, the northern Tilya-Kori Madrasah takes its (4) ______ from the lavish gold leaf applied across the domed ceiling of its central mosque. Known (5) ______ a pinnacle of Islamic architecture, the entire ensemble demonstrates extraordinary mastery of turquoise brickwork, carved marble, and seismic engineering. Following extensive twentieth-century restoration, Registan Square earned UNESCO World Heritage status in 2001 and has stood in its present monumental form for more (6) ______ three centuries.""", [
        ('gap_fill', 'Read the passage about Registan Square and fill in each gap (1-6) with ONE suitable word.', [
            (1, 'Registan Square is famous ______ its three monumental madrasahs.', None, 'for', 'A2'),
            (2, 'In the fifteenth ______, Ulugh Beg commissioned the earliest surviving madrasah.', None, 'century', 'B1'),
            (3, "Yalangtush Bakhodur constructed the Sher-Dor Madrasah directly opposite, ______ mirrors the proportions of Ulugh Beg's facade.", None, 'which', 'B1'),
            (4, 'The northern Tilya-Kori Madrasah takes its ______ from the lavish gold leaf on its ceiling.', None, 'name', 'B1'),
            (5, 'Known ______ a pinnacle of Islamic architecture, the ensemble shows mastery of tilework.', None, 'as', 'B2'),
            (6, 'Registan Square has stood in its present monumental form for more ______ three centuries.', None, 'than', 'A2'),
        ]),
    ]),
    (2, 'Part 2: Matching Programs', """Program A - Aral Rural Clinic Initiative: Operating across remote desert settlements in Karakalpakstan, this mobile primary-care project sends equipped medical vans to villages lacking permanent clinics. Teams conduct pediatric screenings, maternal nutrition workshops, and water-borne illness checks. Open to final-year medical students and registered nurses for four-week summer rotations, the program provides local interpreters and shared dormitory lodging, though participants cover their own international airfare.

Program B - Andean Vision Outreach: Based in high-altitude towns across southern Peru, this surgical mission restores eyesight through free cataract operations and custom eyeglasses. Because procedures take place in temporary field clinics at over 3,500 meters, applicants must be board-certified ophthalmologists, optometrists, or operating-room nurses with at least three years of clinical experience. Intensive two-week camps run twice annually, with competitive travel grants available.

Program C - Mekong Telehealth and Training Corps: Partnering year-round with provincial hospitals in Cambodia and Laos, this capacity-building initiative pairs visiting medical educators with local clinicians. Specialists lead remote diagnostic webinars before spending six months on-site teaching emergency triage and hospital management. Fluent English and prior university or clinical teaching experience are mandatory, and fellows receive a modest monthly living stipend.

Program D - Sahel Emergency Vaccination Drive: This rapid-response immunization effort protects children against measles and polio across rural Chad and Niger. Alongside physicians, the drive actively recruits paramedics, logisticians, and solar cold-chain technicians to maintain vaccine refrigerators in extreme heat. Volunteers commit to eight-week field deployments in tented camps; all flights, medical insurance, and rations are fully funded.""", [
        ('match', 'Match each statement (7-14) with the correct medical mission program (A-D).', [
            (7, 'Volunteers who are still completing their university medical studies can join this program.', [['A', 'A. Aral Rural Clinic Initiative'], ['B', 'B. Andean Vision Outreach'], ['C', 'C. Mekong Telehealth and Training Corps'], ['D', 'D. Sahel Emergency Vaccination Drive']], 'A', 'B1'),
            (8, 'Participants must already have significant experience in academic or clinical instruction.', [['A', 'A. Aral Rural Clinic Initiative'], ['B', 'B. Andean Vision Outreach'], ['C', 'C. Mekong Telehealth and Training Corps'], ['D', 'D. Sahel Emergency Vaccination Drive']], 'C', 'B2'),
            (9, 'All travel, insurance, and food expenses are paid for by the organizing mission.', [['A', 'A. Aral Rural Clinic Initiative'], ['B', 'B. Andean Vision Outreach'], ['C', 'C. Mekong Telehealth and Training Corps'], ['D', 'D. Sahel Emergency Vaccination Drive']], 'D', 'B1'),
            (10, 'Applicants are required to hold specialist qualifications and three years of practice.', [['A', 'A. Aral Rural Clinic Initiative'], ['B', 'B. Andean Vision Outreach'], ['C', 'C. Mekong Telehealth and Training Corps'], ['D', 'D. Sahel Emergency Vaccination Drive']], 'B', 'B2'),
            (11, 'Non-medical professionals who manage transport and cooling equipment are recruited here.', [['A', 'A. Aral Rural Clinic Initiative'], ['B', 'B. Andean Vision Outreach'], ['C', 'C. Mekong Telehealth and Training Corps'], ['D', 'D. Sahel Emergency Vaccination Drive']], 'D', 'B2'),
            (12, 'This initiative focuses specifically on eye surgery and distributing corrective glasses.', [['A', 'A. Aral Rural Clinic Initiative'], ['B', 'B. Andean Vision Outreach'], ['C', 'C. Mekong Telehealth and Training Corps'], ['D', 'D. Sahel Emergency Vaccination Drive']], 'B', 'A2'),
            (13, 'Staff receive a regular monthly allowance during a half-year hospital placement.', [['A', 'A. Aral Rural Clinic Initiative'], ['B', 'B. Andean Vision Outreach'], ['C', 'C. Mekong Telehealth and Training Corps'], ['D', 'D. Sahel Emergency Vaccination Drive']], 'C', 'B1'),
            (14, 'Although accommodation and translation support are free, volunteers buy their own plane tickets.', [['A', 'A. Aral Rural Clinic Initiative'], ['B', 'B. Andean Vision Outreach'], ['C', 'C. Mekong Telehealth and Training Corps'], ['D', 'D. Sahel Emergency Vaccination Drive']], 'A', 'B1'),
        ]),
    ]),
    (3, 'Part 3: Matching Headings', """I. Across the world's oceans, five vast subtropical gyres (circular systems of wind-driven currents shaped by Earth's rotation) gradually pull floating debris inward. Rather than dispersing evenly across open waters, discarded plastics carried from coastlines and shipping lanes become trapped inside these slow-moving oceanic vortices for decades.

II. Despite popular media portrayals of solid floating islands that could support human footsteps, ocean garbage patches resemble murky, shifting soups. The vast majority of debris consists of millimeter-scale microplastics suspended below the surface, interspersed with tangled bundles of abandoned industrial fishing nets known as ghost gear.

III. Marine organisms suffer severe biological consequences within these accumulation zones. Sea turtles and seabirds mistake weathered polymer fragments for prey, filling their stomachs with indigestible material, while whales and seals face fatal entanglement in drifting nets that also leach toxic additives up the food web.

IV. Engineers have deployed floating U-shaped collection barriers in the Pacific and solar-powered conveyor vessels across polluted river mouths to intercept waste before it reaches open water. Nevertheless, high fuel costs, storm damage, and sheer oceanic scale severely limit how much deep-water debris mechanical cleanup alone can recover.

V. Scientists increasingly emphasize upstream policy reforms over ocean-surface skimming. Measures such as extended producer responsibility laws, bans on unnecessary single-use packaging, and mandatory port disposal rebates for commercial fishing vessels aim to cut plastic leakage at its economic and industrial sources.

VI. Monitoring ocean waste remains scientifically challenging because currents constantly disperse fragments vertically and horizontally. Researchers now combine autonomous drifter buoys, deep-water trawl sampling, and multispectral satellite imagery to track shifting debris density and evaluate whether global prevention policies are taking effect.""", [
        ('heading', 'Choose the most suitable heading (A-H) for each paragraph (I-VI) of the passage on ocean garbage patches.', [
            (15, 'Paragraph I', [['A', 'A. Biological harm across the marine food chain'], ['B', 'B. Upstream legislation to stop waste at the source'], ['C', 'C. How ocean currents concentrate floating debris'], ['D', 'D. Technological advances in tracking shifting waste'], ['E', 'E. Revenue losses for coastal tourism industries'], ['F', 'F. Why garbage patches are not solid islands'], ['G', 'G. Engineering cleanups and their practical limits'], ['H', 'H. Deep-sea mining threats to ocean floor habitats']], 'C', 'B2'),
            (16, 'Paragraph II', [['A', 'A. Biological harm across the marine food chain'], ['B', 'B. Upstream legislation to stop waste at the source'], ['C', 'C. How ocean currents concentrate floating debris'], ['D', 'D. Technological advances in tracking shifting waste'], ['E', 'E. Revenue losses for coastal tourism industries'], ['F', 'F. Why garbage patches are not solid islands'], ['G', 'G. Engineering cleanups and their practical limits'], ['H', 'H. Deep-sea mining threats to ocean floor habitats']], 'F', 'B2'),
            (17, 'Paragraph III', [['A', 'A. Biological harm across the marine food chain'], ['B', 'B. Upstream legislation to stop waste at the source'], ['C', 'C. How ocean currents concentrate floating debris'], ['D', 'D. Technological advances in tracking shifting waste'], ['E', 'E. Revenue losses for coastal tourism industries'], ['F', 'F. Why garbage patches are not solid islands'], ['G', 'G. Engineering cleanups and their practical limits'], ['H', 'H. Deep-sea mining threats to ocean floor habitats']], 'A', 'B1'),
            (18, 'Paragraph IV', [['A', 'A. Biological harm across the marine food chain'], ['B', 'B. Upstream legislation to stop waste at the source'], ['C', 'C. How ocean currents concentrate floating debris'], ['D', 'D. Technological advances in tracking shifting waste'], ['E', 'E. Revenue losses for coastal tourism industries'], ['F', 'F. Why garbage patches are not solid islands'], ['G', 'G. Engineering cleanups and their practical limits'], ['H', 'H. Deep-sea mining threats to ocean floor habitats']], 'G', 'B2'),
            (19, 'Paragraph V', [['A', 'A. Biological harm across the marine food chain'], ['B', 'B. Upstream legislation to stop waste at the source'], ['C', 'C. How ocean currents concentrate floating debris'], ['D', 'D. Technological advances in tracking shifting waste'], ['E', 'E. Revenue losses for coastal tourism industries'], ['F', 'F. Why garbage patches are not solid islands'], ['G', 'G. Engineering cleanups and their practical limits'], ['H', 'H. Deep-sea mining threats to ocean floor habitats']], 'B', 'C1'),
            (20, 'Paragraph VI', [['A', 'A. Biological harm across the marine food chain'], ['B', 'B. Upstream legislation to stop waste at the source'], ['C', 'C. How ocean currents concentrate floating debris'], ['D', 'D. Technological advances in tracking shifting waste'], ['E', 'E. Revenue losses for coastal tourism industries'], ['F', 'F. Why garbage patches are not solid islands'], ['G', 'G. Engineering cleanups and their practical limits'], ['H', 'H. Deep-sea mining threats to ocean floor habitats']], 'D', 'C1'),
        ]),
    ]),
    (4, 'Part 4: Academic Reading (MCQ & True/False/Not Given)', """Chronic sleep deprivation is one of the most pervasive yet underestimated threats to human cognitive performance. Controlled laboratory studies demonstrate that restricting adults to six hours of sleep per night for fourteen consecutive days impairs psychomotor vigilance and reaction speed to roughly the same degree as remaining completely awake for forty-eight hours. Strikingly, chronically sleep-restricted participants consistently rate their own alertness as only mildly reduced, revealing a dangerous gap between perceived competence and measurable neurobehavioral decline.

Neuroimaging research points to the prefrontal cortex as especially vulnerable to insufficient rest. When sleep debt accumulates, functional connectivity weakens between prefrontal control networks and the amygdala, the brain's threat-processing center. As a result, tired individuals exhibit heightened emotional reactivity, poorer impulse control, and impaired working memory when juggling complex information.

Sleep also orchestrates distinct stages of memory consolidation. During deep non-rapid eye movement (NREM) slow-wave sleep, synchronized neural oscillations help transfer newly encoded factual memories from the hippocampus to neocortical networks for durable long-term storage. Subsequent rapid eye movement (REM) sleep integrates procedural skills and recalibrates emotional associations. Furthermore, deep NREM sleep triggers expansion of the brain's interstitial channels, enabling the glymphatic system to flush metabolic byproducts such as beta-amyloid, a protein linked to neurodegenerative disease.

While rare genetic variants allow a tiny fraction of people to function well on minimal rest, most individuals cannot adapt physiologically to chronic curtailment. Stimulants like caffeine temporarily block adenosine receptors to mask drowsiness, yet they fail to restore higher-order executive judgment or reverse the structural recovery lost during shortened nights.""", [
        ('mcq', 'Choose the correct answer based on the text.', [
            (21, 'What did controlled laboratory studies find about sleeping six hours a night for two weeks?', abc('Participants adapted completely after the first week', 'Cognitive decline matched two full days without sleep', 'Participants accurately noticed their severe impairment'), 'b', 'B2'),
            (22, 'According to the passage, why does sleep debt increase emotional reactivity?', abc('It weakens communication between the prefrontal cortex and the amygdala', 'It permanently shrinks the hippocampus during NREM sleep', 'It blocks all adenosine receptors across the brainstem'), 'a', 'C1'),
            (23, 'Which function is specifically attributed to deep NREM slow-wave sleep?', abc('Calibrating emotional memories alongside procedural motor skills', 'Stimulating genetic variants that shorten nightly sleep needs', 'Transferring factual memories to the neocortex and clearing metabolic waste'), 'c', 'B2'),
            (24, "What does the author conclude about caffeine's role in managing sleep deprivation?", abc('It restores executive judgment as effectively as deep sleep', 'It conceals tiredness temporarily without repairing cognitive deficits', 'It accelerates the clearance of beta-amyloid from the brain'), 'b', 'B2'),
        ]),
        ('tfng', 'Do the statements agree with the information in the text? True, False or Not Given.', [
            (25, 'People suffering from chronic sleep restriction usually realize how badly their performance has dropped.', TFNG, 'false', 'B2'),
            (26, 'REM sleep contributes to the integration of procedural skills.', TFNG, 'true', 'B2'),
            (27, 'Caffeine restores higher-order executive judgment to normal levels after several short nights.', TFNG, 'false', 'B2'),
            (28, 'Most people with genetic short-sleeper variants live longer than average sleepers.', TFNG, 'ng', 'C1'),
            (29, 'For the vast majority of adults, the body cannot truly adapt to long-term sleep loss.', TFNG, 'true', 'B1'),
        ]),
    ]),
    (5, 'Part 5: Academic Reading (Multiple Choice)', """As digital assets have grown from niche cryptographic experiments into multi-trillion-dollar markets, governments worldwide have grappled with how to regulate cryptocurrencies without extinguishing technological innovation. Proponents of stringent oversight argue that high-profile exchange insolvencies, market manipulation, and ransomware payments demonstrate why digital tokens must face rules comparable to traditional finance. Without mandatory reserve audits, strict anti-money laundering checks, and licensing standards for trading platforms, retail investors remain exposed to fraud and sudden liquidity freezes. Central bankers also warn that widely adopted stablecoins pegged to national currencies could trigger bank runs during financial stress unless issuers hold transparent, fully liquid reserves.

Conversely, industry advocates and blockchain researchers caution that heavy-handed enforcement risks pushing startups toward loosely supervised offshore jurisdictions while stifling legitimate innovation. They highlight how decentralized protocols enable low-cost cross-border remittances, programmable escrow contracts, and financial inclusion for unbanked populations. Critics further contend that applying century-old securities statutes to autonomous, open-source software creates legal ambiguity, because decentralized networks often lack a single corporate issuer capable of filing standard financial disclosures.

Global regulators have consequently adopted divergent strategies. The European Union introduced the Markets in Crypto-Assets (MiCA) framework, establishing harmonized licensing rules across member states for exchanges and stablecoin issuers. Other major economies have relied heavily on case-by-case litigation, sparking debate over regulatory clarity. Meanwhile, several central banks are piloting state-backed central bank digital currencies (CBDCs) to modernize payment settlement while preserving sovereign monetary control, leaving open whether public and private digital money will ultimately compete or coexist.""", [
        ('mcq', 'Read the passage on cryptocurrency regulation and choose the correct answer (a, b, or c) for questions 30-35.', [
            (30, 'Why do supporters of strict cryptocurrency regulation cite past exchange insolvencies?', abc('To show that retail investors suffer without reserve audits and licensing', 'To prove that decentralized blockchains cannot operate offshore', 'To encourage central banks to replace all private commercial banks'), 'a', 'B2'),
            (31, 'What specific concern do central bankers raise regarding widely adopted stablecoins?', abc('They rely on outdated securities disclosures from corporate issuers', 'They could provoke bank runs if issuers lack transparent liquid reserves', 'They make cross-border remittances too slow for unbanked citizens'), 'b', 'C1'),
            (32, 'According to industry advocates, why is applying legacy securities law to decentralized protocols problematic?', abc('Decentralized protocols refuse to accept programmable escrow features', 'Offshore jurisdictions prohibit open-source cryptographic research', 'Such networks often lack a central corporate entity to file disclosures'), 'c', 'C1'),
            (33, "How does the European Union's MiCA framework differ from litigation-based approaches?", abc('It bans all stablecoins across EU member states', 'It creates uniform licensing standards across participating countries', 'It exempts trading platforms from anti-money laundering checks'), 'b', 'B2'),
            (34, 'What is the primary purpose of piloting central bank digital currencies (CBDCs) mentioned in the text?', abc('To eliminate the need for commercial financial innovation', 'To modernize payment settlement while keeping sovereign monetary control', 'To force startups to relocate to offshore jurisdictions'), 'b', 'B2'),
            (35, 'Which description best captures the tone and structure of the passage?', abc('A balanced overview contrasting oversight arguments with innovation concerns', 'A promotional essay urging investors to buy private stablecoins', 'A technical manual explaining how to program smart contracts'), 'a', 'B2'),
        ]),
    ]),
]


# ======================================================================
# READING MOCK TEST 8 (CEFR Multilevel - 35 Questions)
# ======================================================================

READING_MOCK_8_PARTS = [
    (1, 'Part 1: Gap Fill', """Traditional Uzbek cuisine reflects centuries of nomadic and settled Silk Road traditions, placing hospitality and slow-cooked communal dishes at the center of daily life. At the heart of every celebration lies plov, known locally (1) ______ osh, a fragrant rice dish prepared in a heavy cast-iron cauldron called a kazan. Cooks begin by searing lamb or beef in hot oil alongside sliced onions and sweet yellow carrots, (2) ______ give the meal its signature golden color and gentle sweetness. Whole bulbs of garlic, chickpeas, and toasted cumin seeds are layered beneath long-grain rice, which is simmered gently and allowed (3) ______ absorb all the savory broth. Equally beloved across Uzbekistan is samsa, a savory baked pastry stuffed with finely diced meat, onions, and fragrant spices. Rather (4) ______ using a conventional flat baking tray, bakers press raw pastries directly onto the blistering clay walls of a wood-fired tandoor oven, producing a crisp, golden crust. Meanwhile, street markets and teahouses fill the evening air with the smoky aroma of shashlik. Cubes of marinated meat are threaded onto metal skewers and grilled over glowing fruitwood charcoal, making shashlik one of the (5) ______ popular street foods in the country. Together, these iconic dishes showcase how simple regional ingredients are transformed (6) ______ extraordinary culinary heritage.""", [
        ('gap_fill', 'Read the passage about traditional Uzbek cuisine and fill in each gap (1-6) with ONE suitable word.', [
            (1, 'Plov is known locally ______ osh and is prepared in a heavy cast-iron cauldron.', None, 'as', 'A2'),
            (2, 'Cooks sear meat alongside onions and sweet yellow carrots, ______ give the meal its golden color.', None, 'which', 'B1'),
            (3, 'Long-grain rice is simmered gently and allowed ______ absorb all the savory broth.', None, 'to', 'A2'),
            (4, 'Rather ______ using a flat baking tray, bakers press pastries onto hot clay tandoor walls.', None, 'than', 'B1'),
            (5, 'Grilled over glowing charcoal, shashlik is one of the ______ popular street foods in the country.', None, 'most', 'A2'),
            (6, 'These dishes showcase how simple regional ingredients are transformed ______ extraordinary culinary heritage.', None, 'into', 'B2'),
        ]),
    ]),
    (2, 'Part 2: Matching Programs', """Program A - Kyoto Cultural Homestay Academy: Designed for beginner to lower-intermediate learners (A1-B1), this four-week summer Japanese program combines morning small-group speaking classes with afternoon workshops in calligraphy and tea ceremony. Students stay with vetted local host families who provide daily breakfast and dinner. Tuition covers airport transfers and an unlimited city subway pass.

Program B - Salamanca Academic Spanish Institute: Aimed at advanced learners (B2-C1) preparing for Hispanic university degrees, this twelve-week intensive course develops academic essay writing, literary analysis, and formal seminar debate. Applicants must pass an online placement test prior to arrival. Participants live in shared university residence halls alongside Spanish undergraduates.

Program C - Lyon Culinary and Business French Retreat: Tailored for hospitality managers, chefs, and wine professionals, this compact two-week immersion offers flexible one-on-one coaching in workplace terminology, client negotiation, and culinary vocabulary. Afternoons include guided visits to regional food markets and restaurant kitchens. Guests reside in private studio apartments, and no prior academic transcripts are required.

Program D - Almaty Central Asian Language Lab: This eight-week Russian and Kazakh immersion enforces a strict daily language pledge prohibiting English inside classrooms and social clubs. Morning grammar drills pair with afternoon volunteer placements at local civic organizations and media outlets. Shared apartments are provided, and postgraduate researchers may apply for partial merit scholarships.""", [
        ('match', 'Match each statement (7-14) with the correct language immersion program (A-D).', [
            (7, 'Participants must follow a strict rule forbidding the use of English during activities.', [['A', 'A. Kyoto Cultural Homestay Academy'], ['B', 'B. Salamanca Academic Spanish Institute'], ['C', 'C. Lyon Culinary and Business French Retreat'], ['D', 'D. Almaty Central Asian Language Lab']], 'D', 'B1'),
            (8, 'This short program focuses on specialized business and food-industry communication.', [['A', 'A. Kyoto Cultural Homestay Academy'], ['B', 'B. Salamanca Academic Spanish Institute'], ['C', 'C. Lyon Culinary and Business French Retreat'], ['D', 'D. Almaty Central Asian Language Lab']], 'C', 'B2'),
            (9, 'Students are required to complete a language assessment before arriving on campus.', [['A', 'A. Kyoto Cultural Homestay Academy'], ['B', 'B. Salamanca Academic Spanish Institute'], ['C', 'C. Lyon Culinary and Business French Retreat'], ['D', 'D. Almaty Central Asian Language Lab']], 'B', 'B1'),
            (10, 'Accommodation with local families includes morning and evening meals.', [['A', 'A. Kyoto Cultural Homestay Academy'], ['B', 'B. Salamanca Academic Spanish Institute'], ['C', 'C. Lyon Culinary and Business French Retreat'], ['D', 'D. Almaty Central Asian Language Lab']], 'A', 'A2'),
            (11, 'University graduates conducting advanced research may receive partial financial support.', [['A', 'A. Kyoto Cultural Homestay Academy'], ['B', 'B. Salamanca Academic Spanish Institute'], ['C', 'C. Lyon Culinary and Business French Retreat'], ['D', 'D. Almaty Central Asian Language Lab']], 'D', 'B2'),
            (12, 'Learners receive individualized private tutoring rather than group classroom lessons.', [['A', 'A. Kyoto Cultural Homestay Academy'], ['B', 'B. Salamanca Academic Spanish Institute'], ['C', 'C. Lyon Culinary and Business French Retreat'], ['D', 'D. Almaty Central Asian Language Lab']], 'C', 'B1'),
            (13, 'This twelve-week course is intended for advanced learners aiming to enter university.', [['A', 'A. Kyoto Cultural Homestay Academy'], ['B', 'B. Salamanca Academic Spanish Institute'], ['C', 'C. Lyon Culinary and Business French Retreat'], ['D', 'D. Almaty Central Asian Language Lab']], 'B', 'B2'),
            (14, 'Participants take part in traditional artistic and tea-making sessions after morning study.', [['A', 'A. Kyoto Cultural Homestay Academy'], ['B', 'B. Salamanca Academic Spanish Institute'], ['C', 'C. Lyon Culinary and Business French Retreat'], ['D', 'D. Almaty Central Asian Language Lab']], 'A', 'A2'),
        ]),
    ]),
    (3, 'Part 3: Matching Headings', """I. Tropical rainforests across the Amazon, Congo Basin, and Southeast Asia are disappearing at an alarming pace. Once regarded as stable reservoirs absorbing billions of tons of carbon dioxide, severely degraded stretches of primary forest now release more greenhouse gases than they store.

II. Commercial agriculture drives the overwhelming majority of large-scale clearing. Expanding cattle pastures, soybean plantations, and palm oil estates consume vast tracts of woodland each year, while newly bulldozed logging roads open remote forest interiors to uncontrolled settlement and mining.

III. Beyond carbon emissions, habitat fragmentation threatens millions of endemic plant and animal species adapted to dense canopy life. Simultaneously, forest destruction displaces indigenous communities whose traditional stewardship has historically served as one of the strongest barriers against illegal encroachment.

IV. Clearing tropical trees also disrupts regional climate systems through weakened transpiration. Massive forests pump moisture skyward to sustain continental "flying rivers" of rainfall; once stripped away, neighboring farmlands suffer severe droughts, topsoil erosion, and unpredictable monsoon failures hundreds of kilometers downwind.

V. Modern enforcement increasingly relies on satellite monitoring platforms equipped with cloud-penetrating radar that alerts rangers to illegal clearing within days. Yet technological detection alone often stalls when local agencies lack funding, patrol personnel, or judicial backing to prosecute powerful violators.

VI. Halting forest loss requires pairing stricter law enforcement with viable economic alternatives. Zero-deforestation supply-chain certifications, agroforestry systems, and payments for ecosystem services show encouraging results, particularly where governments formally recognize local land tenure and reward communities for keeping trees standing.""", [
        ('heading', 'Choose the most suitable heading (A-H) for each paragraph (I-VI) of the passage on tropical deforestation.', [
            (15, 'Paragraph I', [['A', 'A. Remote surveillance and obstacles to enforcement'], ['B', 'B. Wildlife decline and threats to indigenous stewards'], ['C', 'C. How urban rooftops reduce city temperatures'], ['D', 'D. Economic incentives and community-based solutions'], ['E', 'E. The global scale of vanishing carbon sinks'], ['F', 'F. Wildfire patterns in frozen northern forests'], ['G', 'G. Farming and road networks as primary causes'], ['H', 'H. Knock-on effects on regional rainfall and soils']], 'E', 'B2'),
            (16, 'Paragraph II', [['A', 'A. Remote surveillance and obstacles to enforcement'], ['B', 'B. Wildlife decline and threats to indigenous stewards'], ['C', 'C. How urban rooftops reduce city temperatures'], ['D', 'D. Economic incentives and community-based solutions'], ['E', 'E. The global scale of vanishing carbon sinks'], ['F', 'F. Wildfire patterns in frozen northern forests'], ['G', 'G. Farming and road networks as primary causes'], ['H', 'H. Knock-on effects on regional rainfall and soils']], 'G', 'B1'),
            (17, 'Paragraph III', [['A', 'A. Remote surveillance and obstacles to enforcement'], ['B', 'B. Wildlife decline and threats to indigenous stewards'], ['C', 'C. How urban rooftops reduce city temperatures'], ['D', 'D. Economic incentives and community-based solutions'], ['E', 'E. The global scale of vanishing carbon sinks'], ['F', 'F. Wildfire patterns in frozen northern forests'], ['G', 'G. Farming and road networks as primary causes'], ['H', 'H. Knock-on effects on regional rainfall and soils']], 'B', 'B2'),
            (18, 'Paragraph IV', [['A', 'A. Remote surveillance and obstacles to enforcement'], ['B', 'B. Wildlife decline and threats to indigenous stewards'], ['C', 'C. How urban rooftops reduce city temperatures'], ['D', 'D. Economic incentives and community-based solutions'], ['E', 'E. The global scale of vanishing carbon sinks'], ['F', 'F. Wildfire patterns in frozen northern forests'], ['G', 'G. Farming and road networks as primary causes'], ['H', 'H. Knock-on effects on regional rainfall and soils']], 'H', 'C1'),
            (19, 'Paragraph V', [['A', 'A. Remote surveillance and obstacles to enforcement'], ['B', 'B. Wildlife decline and threats to indigenous stewards'], ['C', 'C. How urban rooftops reduce city temperatures'], ['D', 'D. Economic incentives and community-based solutions'], ['E', 'E. The global scale of vanishing carbon sinks'], ['F', 'F. Wildfire patterns in frozen northern forests'], ['G', 'G. Farming and road networks as primary causes'], ['H', 'H. Knock-on effects on regional rainfall and soils']], 'A', 'B2'),
            (20, 'Paragraph VI', [['A', 'A. Remote surveillance and obstacles to enforcement'], ['B', 'B. Wildlife decline and threats to indigenous stewards'], ['C', 'C. How urban rooftops reduce city temperatures'], ['D', 'D. Economic incentives and community-based solutions'], ['E', 'E. The global scale of vanishing carbon sinks'], ['F', 'F. Wildfire patterns in frozen northern forests'], ['G', 'G. Farming and road networks as primary causes'], ['H', 'H. Knock-on effects on regional rainfall and soils']], 'D', 'C1'),
        ]),
    ]),
    (4, 'Part 4: Academic Reading (MCQ & True/False/Not Given)', """For decades, the placebo effect was dismissed as mere patient imagination or natural recovery mistaken for therapeutic success. Modern neuroscience has overturned that view by demonstrating that inert treatments can trigger measurable biochemical changes when administered in a supportive clinical context. Brain imaging studies reveal that when patients believe an inactive cream or sugar pill will relieve pain, neural networks in the prefrontal cortex signal the brainstem to release endogenous opioids and endocannabinoids, genuinely dampening incoming pain transmission.

Two psychological mechanisms underpin this response: conscious expectation and classical conditioning. Verbal reassurance from a trusted physician strengthens expectation, whereas repeated pairing of a capsule's color or ritual with an active drug trains the nervous system to produce similar physiological shifts even after the active ingredient is removed. Conversely, warning patients too starkly about possible side effects can trigger a "nocebo" effect, generating real nausea or headaches from an inert substance.

Crucially, placebo responses have well-defined biological limits. While inert interventions produce substantial improvements in subjective symptoms such as chronic pain, fatigue, nausea, and mild anxiety, controlled evidence shows they rarely alter underlying organic pathology; placebos do not shrink malignant tumors or clear bacterial infections.

In clinical research, double-blind randomized controlled trials remain essential to separate a drug's specific pharmacological action from placebo effects. Intriguingly, recent trials using "open-label" placebos (where patients with irritable bowel syndrome or back pain are explicitly informed their pills contain no active medicine) still documented meaningful symptom relief when clinicians explained how bodily conditioning operates.""", [
        ('mcq', 'Choose the correct answer based on the text.', [
            (21, 'What have neuroimaging studies shown about placebo pain relief?', abc('It relies purely on statistical errors during clinical measurements', 'It stimulates the release of natural pain-relieving brain chemicals', 'It permanently blocks sensory nerves in the skin'), 'b', 'B2'),
            (22, "According to the passage, how does a 'nocebo' effect occur?", abc('When patients receive an overdose of active medication', 'When a clinician ignores classical conditioning entirely', 'When stark warnings about side effects induce real symptoms from an inert pill'), 'c', 'B2'),
            (23, 'Which limitation of placebo treatments is emphasized in the third paragraph?', abc('They cannot cure underlying biological diseases such as cancer or infections', 'They are ineffective for chronic back pain or mild anxiety', 'They work only when patients are unaware of taking any pill'), 'a', 'B2'),
            (24, "What surprising result emerged from recent 'open-label' placebo studies?", abc('Inert pills worsened symptoms once patients learned the truth', 'Patients still gained symptom relief even knowing the pills were inactive', 'Open-label placebos eliminated the need for randomized trials'), 'b', 'C1'),
        ]),
        ('tfng', 'Do the statements agree with the information in the text? True, False or Not Given.', [
            (25, 'Modern neuroscience views the placebo effect as purely imaginary.', TFNG, 'false', 'B1'),
            (26, "Repeatedly associating a pill's appearance with real relief can condition a physiological response.", TFNG, 'true', 'B2'),
            (27, 'Placebo treatments produce stronger effects in older adults than in younger patients.', TFNG, 'ng', 'B2'),
            (28, 'Double-blind randomized trials help researchers distinguish drug efficacy from placebo responses.', TFNG, 'true', 'B2'),
            (29, 'In open-label placebo trials, physicians avoid explaining how conditioning works.', TFNG, 'false', 'C1'),
        ]),
    ]),
    (5, 'Part 5: Academic Reading (Multiple Choice)', """Few policy dilemmas in the digital era are as contentious as balancing individual privacy against national security. As everyday communication has shifted onto cloud servers and smartphones protected by end-to-end encryption, intelligence and law-enforcement agencies warn of "going dark," a growing inability to intercept messages even when investigators hold valid judicial warrants. Security officials argue that encrypted messaging platforms and anonymized payment tools can shield terrorist networks, cybercriminals, and human traffickers from timely detection, placing lives and critical infrastructure at risk.

Privacy advocates and cybersecurity specialists counter that weakening encryption through government-mandated "backdoors" or key-escrow systems introduces unacceptable systemic danger. Mathematicians and software engineers emphasize that cryptographic code cannot distinguish between a legitimate investigator and a malicious intruder: any intentional access flaw built for police could eventually be exploited by foreign intelligence services or criminal hackers, jeopardizing online banking, hospital records, and power-grid defenses for millions of innocent citizens.

Rather than breaking encryption outright, legal scholars increasingly propose targeted alternatives grounded in proportionality and strict oversight. Investigators can often lawfully acquire unencrypted metadata, cloud backups, or device-level access under narrow court orders without compromising the mathematical integrity of communication networks for everyone else. Independent privacy courts, mandatory transparency reports, and statutory limits on bulk data retention offer additional safeguards. Ultimately, democratic societies face an ongoing challenge: ensuring security agencies possess focused tools to prevent severe threats while upholding the constitutional freedoms that make open digital life worth protecting.""", [
        ('mcq', 'Read the passage on digital privacy and national security and choose the correct answer (a, b, or c) for questions 30-35.', [
            (30, "What does the phrase 'going dark' refer to in the first paragraph?", abc('Power-grid failures caused by foreign cyberattacks', 'Investigators losing visibility into encrypted communications despite having warrants', 'Citizens deleting all their cloud backups voluntarily'), 'b', 'B2'),
            (31, 'Why do cybersecurity experts oppose building encryption backdoors for police use?', abc('Backdoors slow down smartphone battery life too severely', 'End-to-end encryption is already easy for courts to bypass mathematically', 'Any engineered weakness can also be exploited by hostile actors and criminals'), 'c', 'C1'),
            (32, 'Which systems do experts warn could be endangered by compromised cryptographic standards?', abc('Banking services, hospital databases, and power grids', 'Only anonymized payment tools used by traffickers', 'Traditional paper filing cabinets inside courthouses'), 'a', 'B2'),
            (33, 'What approach do legal scholars favor instead of weakening network-wide encryption?', abc('Banning cloud backups and personal smartphones completely', 'Acquiring metadata or device data under narrow judicial warrants', 'Allowing bulk data collection without independent court oversight'), 'b', 'C1'),
            (34, 'Why do scholars advocate independent privacy courts and transparency reports?', abc('To replace criminal investigations with automated software', 'To help technology firms avoid paying national taxes', 'To act as safeguards preventing excessive surveillance'), 'c', 'B2'),
            (35, "What is the author's main conclusion in the final sentence?", abc('Democratic nations must balance targeted threat prevention with constitutional privacy', 'National security agencies should abandon digital investigations altogether', 'Encryption will soon become obsolete due to cloud computing'), 'a', 'B2'),
        ]),
    ]),
]


L3_P1_AUDIO_SCRIPT = """--- Conversation 1: Doctor Appointment ---
Receptionist: Good morning, Meadowbrook Medical Clinic, Sarah speaking. How can I help you today?
Liam: Oh, hi Sarah. Um, my name is Liam Carter, and I'd like to book an appointment with Dr. Patel, if possible. I've had a stubborn cough for nearly ten days now.
Receptionist: Of course, Mr. Carter. Let me pull up Dr. Patel's schedule... [pause] Right, let's see. He has an opening on Tuesday morning at ten-thirty. Would that work for you?
Liam: Ah, Tuesday's tricky for me -- I'm teaching a workshop until noon. Anything later in the week, maybe Wednesday?
Receptionist: Wednesday is completely booked, I'm afraid. Wait -- how about Thursday afternoon at two-fifteen? Someone just rescheduled that slot.
Liam: Thursday at two-fifteen? Yes, that's ideal. Thank you.
Receptionist: Great, I've put you down for Thursday. Oh, one quick thing before you go -- our records show you take mild allergy tablets occasionally. Please make sure you bring your current prescription with you so Dr. Patel can check the dosage.
Liam: Will do, I'll pop it in my bag tonight. Thanks for your help!
Receptionist: You're very welcome. See you then.

--- Conversation 2: Train Ticket ---
Clerk: Next please! Morning, where are you heading today?
Maya: Hi there. I need a return ticket to Bristol, please -- coming back tomorrow evening.
Clerk: Sure. Let's check the departures... Well, there's a ten-forty-five train, though you'd have to change at Reading. Or there's a direct one leaving at eleven-twenty.
Maya: Oh, direct sounds much easier with my suitcase. How much is that?
Clerk: For an off-peak return, the standard fare is thirty-four pounds... um, unless you happen to have a student railcard?
Maya: Yes! Hang on, let me find it in my wallet... here you go.
Clerk: Perfect, that brings it down to twenty-eight pounds. Let me print that for you. [pause] Here are your tickets. Now, the Bristol train normally departs from Platform four, wait -- let me glance at the live board behind me. Ah, good thing I checked! Today there's track maintenance, so it's leaving from Platform seven instead.
Maya: Platform seven, got it. Thanks so much!
Clerk: Have a pleasant trip.

--- Conversation 3: Campus Tour ---
Hannah: Welcome to Northbridge University, everyone! I'm Hannah, a third-year architecture student, and I'll be showing you around today. Feel free to interrupt with questions.
Tariq: Hi Hannah, I'm Tariq. Is that big brick building across the quad the main library?
Hannah: Good eye -- yes, that's the historic Old Library. Normally it's packed with students, um, though right now you can't actually go inside because it's undergoing major roof and electrical renovation until November. In the meantime, all study desks and borrowing services have moved to the Science Annex.
Tariq: Right, makes sense. What about sports facilities? I saw the gym brochure online.
Hannah: Oh, the Sports Complex is just past those trees! Full-time students get free access to the fitness studio and the twenty-five-meter indoor swimming pool just by tapping their ID card. The only thing with an extra charge is the indoor climbing wall, which costs a small fee per semester to cover safety gear and instructors.
Tariq: Nice -- good to know before I pack my climbing shoes!

--- Conversation 4: Restaurant Reservation ---
Marco: Good afternoon, Harbor Bistro, Marco speaking.
Elena: Hi Marco, it's Elena Brooks calling. I have a reservation for six people this Friday at seven o'clock, and I was hoping to push it back a little -- maybe to seven-forty-five?
Marco: Let me check our Friday book... [pause] Seven-forty-five for six... yes, we can certainly adjust that. May I ask if it's just a schedule change, or do you need a larger table too?
Elena: Still six of us, actually. Two friends are coming down from Manchester, and their train arrives later than expected, so seven was cutting it too close.
Marco: Completely understandable. Now, you originally requested our garden terrace, didn't you? Um, to be honest, the weather forecast is calling for strong coastal winds on Friday evening, so it might get chilly out there. I'd strongly recommend switching to an indoor table by the front window -- it's quiet and still has a lovely harbor view.
Elena: Oh, thank you for flagging that! Window indoors sounds much better. Also, one of our guests has a severe peanut allergy, just so the kitchen knows.
Marco: Noted on your booking, Ms. Brooks. We'll see you Friday at seven-forty-five!"""

L3_P2_AUDIO_SCRIPT = """Curator: Good afternoon, everyone, and welcome to the West Gallery preview of our newest exhibition, "Fired in Time: Daily Life and Trade in Bronze Age Pottery." My name is Dr. Claire Bennett, and I'm the senior curator here at the City Archaeological Museum.

Before we walk among the display cases, let me share a few surprises hidden inside these clay vessels. Today's exhibition brings together over one hundred and forty ceramic objects dating roughly from 2400 to 1600 BCE, excavated from ancient settlements across southern Central Asia and Mesopotamia.

Now, when visitors picture archaeology, they often imagine dazzling gold crowns or unbroken royal vases. In reality, archaeologists get far more excited about piles of broken pottery fragments. Why? Well, unlike bronze tools or silver coins, fired clay cannot be melted down and reused, and it doesn't rust away in damp soil. That means broken shards survive for thousands of years, giving us an unbroken timeline of ordinary household life.

If you look closely at the first case on your left, you'll notice a dramatic shift in craftsmanship. Earlier pots were coiled slowly by hand, leaving slight irregularities in thickness. Around 2200 BCE, however, workshops adopted the fast potter's wheel, allowing artisans to throw thin, symmetrical walls in a fraction of the time. Even more impressive were their two-chamber updraft kilns. By burning fuel in a lower pit and letting hot air rise into a sealed upper chamber, potters kept ash and dark smoke completely away from the clay -- which is why these bowls have such clean, pale cream surfaces rather than soot stains.

For decades, scholars assumed these plain, undecorated storage jars were strictly local kitchenware. Yet recent chemical residue tests inside the porous clay turned that assumption upside down. Micro-traces of sesame oil, fermented barley, and wild pistachio resin show that modest jars like these actually carried valued goods hundreds of kilometers along early overland caravan routes. Notice, by the way, the deep reddish decoration on several pieces -- that comes from natural iron-oxide slip; vibrant cobalt blue glazes wouldn't appear in this region until many centuries later.

[pause] You might wonder how our conservation team reassembles shattered jars like the tall amphora in the center. A common misconception is that museums cement pieces together with permanent industrial glue so they never fall apart again. In truth, we never use permanent adhesives. Conservators apply a gentle, reversible solution so future researchers with better tools can safely separate and re-examine individual fragments.

Right, just a couple of practical notes before you explore. The exhibition remains open through the fifteenth of October. Audio guides -- with commentary on thirty highlight objects -- are included completely free with your admission ticket at the main desk. If you'd like to try shaping clay on a traditional kick-wheel yourself, our weekend workshops run Saturdays and Sundays, though spaces are capped at fifteen people, so please book your spot on our website ahead of time rather than waiting until arrival. Thank you, and enjoy the gallery!"""

L3_P3_AUDIO_SCRIPT = """Prof. Harrison: Come on in, Maya and Leo. Have a seat. So, how is your seminar presentation on urban renewable energy coming along?
Maya: Well, Professor Harrison, we've gathered solid data on falling solar panel prices over the last decade... um, actually, when I reviewed your notes on my first draft yesterday, I realized a major gap. While I showed how cheap panels have become in summer, I completely overlooked seasonal intermittency -- why solar output drops sharply right when northern cities hit peak winter heating demand.
Prof. Harrison: Good catch, Maya. Addressing that winter gap early will make your argument far more credible. Leo, you were looking into grid storage, right? Can utility-scale lithium-ion batteries solve that seasonal problem?
Leo: Honestly, after digging into the cost models, I don't think they can. Lithium-ion prices have certainly fallen, and battery parks are fantastic at smoothing out hour-to-hour fluctuations -- say, storing midday sun for the evening rush. But if you try using lithium-ion banks to bridge a gloomy, windless two-week stretch in January, the sheer volume of cells required becomes wildly uneconomical.
Prof. Harrison: Exactly. It's a classic distinction between power duration and seasonal backup. What about pumped-storage hydroelectricity? People often propose pumping water uphill into reservoirs when power is cheap.
Leo: Well, it's reliable and lasts for decades...
Prof. Harrison: True, it's our oldest large-scale storage technology. Still, I'd caution against treating it as a universal answer. You need two steep reservoirs at different elevations, plus an abundant water supply -- so suitable geographic locations are scarce, and flooding river valleys raises serious ecological concerns.
Maya: That actually connects to what Leo and I debated regarding green hydrogen. At first I was skeptical because splitting water with electricity wastes a chunk of energy compared to sending power straight through wires.
Leo: Right, and I completely agree it makes no sense for everyday passenger cars -- batteries win there easily. Still, Maya and I reached the same conclusion in the end: for sectors like steelmaking and ocean shipping, where heavy batteries aren't practical, green hydrogen is probably unavoidable.
Prof. Harrison: That's a very mature nuance -- matching the energy carrier to the sector rather than picking one silver bullet. Leo, did anything surprise you while reviewing wind energy trends?
Leo: Definitely offshore wind. I'd assumed deep-water floating turbines were still purely experimental prototypes sitting in engineering labs. Seeing full-scale commercial floating arrays already supplying coastal towns in Scotland and Norway genuinely caught me off guard.
Prof. Harrison: Yes, deep-water engineering has moved faster than many forecasts predicted. Now, thinking structurally -- what do you two believe is the single biggest bottleneck slowing renewable deployment right now?
Maya: Lack of private investment capital?
Leo: Or shortages of raw minerals like copper and neodymium?
Prof. Harrison: Those are real pressures, certainly, yet neither is the primary brake today. Capital is actually pouring in, and turbine factories are scaling up. The sharpest bottleneck is aging transmission grids that weren't built for decentralized power, combined with multi-year permitting queues holding up new wind and solar connections.
Maya: Ah, that links directly to my section on neighborhood microgrids! What stands out to me isn't cost savings -- microgrids definitely don't slash upfront equipment bills for homeowners. Instead, when severe storms knock down regional transmission lines, a local microgrid paired with community batteries can isolate itself safely and keep clinics, water pumps, and emergency shelters powered during wider blackouts.
Prof. Harrison: Well put. Now, before next Tuesday's seminar, your slide deck looks a bit long at thirty-two slides. What are you planning to tighten?
Maya: I was wondering if we should drop the policy recommendations entirely?
Prof. Harrison: Keep the policy recommendations -- just keep them concise.
Leo: How about trimming the historical background slides on 1970s energy crises? That would free up five minutes to walk through two concrete grid-upgrade case studies, maybe Denmark and Texas.
Maya: Yes, cutting the history section works way better. Let's do that -- if you pull the Texas grid figures tonight, I'll map out the Danish interconnectors.
Prof. Harrison: Sounds like a solid plan. See you both next Tuesday."""

L3_P4_AUDIO_SCRIPT = """Dr. Vance: Good morning, everyone. Please settle down -- let's dive straight into today's lecture on the neuroscience of memory and learning.

Have you ever spent four hours highlighting a textbook, felt completely confident the night before an exam, and then drawn a total blank the moment you turned over the test paper? If so, your brain wasn't broken -- you simply bumped up against the limits of how biological memory actually works.

Let's start with short-term working memory -- the mental scratchpad you use to hold a phone number or follow a multi-step instruction. Back in 1956, psychologist George Miller famously proposed that working memory holds roughly seven items, plus or minus two. Wait -- before you write down seven, modern cognitive experiments led by Nelson Cowan showed that Miller's participants were secretly grouping digits together. When you prevent mental rehearsal, the core capacity of working memory is actually closer to four independent items. Just four!

Of course, we constantly bypass that narrow limit through a trick called chunking. Think about how you remember a long string of letters like F-B-I-U-S-A-B-B-C: nine random letters overwhelm working memory, yet grouped into three familiar acronyms -- FBI, USA, BBC -- they take up only three slots. Chunking packages scattered details into meaningful units so your scratchpad can handle complex ideas.

Now, how do fleeting thoughts turn into durable knowledge? Here we have to look deep inside the temporal lobe at a seahorse-shaped structure called the hippocampus. While the nearby amygdala tags experiences with emotional urgency, the hippocampus acts as a temporary indexing hub, binding sights, sounds, and concepts together so they can gradually be stored across the outer cerebral cortex.

Crucially, that transfer doesn't finish while you're sitting in a lecture hall. Much of the heavy lifting happens overnight. During deep slow-wave sleep, neurons in the hippocampus literally replay the day's firing patterns at high speed -- a biological process neuroscientists call memory consolidation. Pulling an all-nighter before a final exam doesn't merely leave you tired; it physically cuts off the consolidation window your brain needed to stabilize what you studied.

Emotion and stress also reshape recall in surprising ways. A brief burst of adrenaline right after an event can sharpen attention, yet chronic, ongoing stress does the exact opposite. Prolonged stress floods the bloodstream with the hormone cortisol, which binds to receptors in the hippocampus and actively disrupts both memory formation and retrieval. That explains why extreme test anxiety can freeze recall of material you genuinely knew the evening before.

So, what study habits actually align with brain biology? Let's contrast what feels easy with what truly builds lasting circuits. When students passively re-read notes or highlight pages three times in a row, the text looks increasingly familiar. Cognitive psychologists warn that this creates an illusion of fluency -- you mistake smooth recognition for real mastery.

To replace passive recognition with durable memory, the brain needs effortful retrieval practice. Every time you close your book and force yourself to recall a definition or solve a blank problem from scratch, you send a signal along those neural pathways that the information matters and must be reinforced.

Timing matters just as much as effort. Reviewing material in shorter bursts spaced out across several days consistently outperforms massed cramming the night before an assessment, even when total study hours are identical. Equally powerful is a technique called interleaving. Instead of practicing twenty identical algebra problems in a single block, interleaving mixes different problem types within one study session -- forcing your brain to identify which strategy fits each problem before solving it.

Finally, don't neglect what happens away from your desk. Research shows physical movement directly primes learning circuits. Some earlier studies tested forty-five-minute workouts, yet recent trials indicate that just twenty minutes of moderate aerobic exercise -- like brisk cycling or walking shortly after learning -- significantly improves delayed retention. Why? Moderate exercise elevates growth factors that nourish neurons and support synaptic plasticity, the brain's remarkable capacity to strengthen and rewire its connections throughout life.

Next week, we'll examine what happens when those memory circuits break down in clinical conditions. Have a great afternoon."""

L4_P1_AUDIO_SCRIPT = """--- Conversation 1: Gym Membership ---
Receptionist: Hi there! Welcome to Peak Fitness Center. Are you looking to sign up today, or just taking a look around?
Samira: Hi! I'm hoping to join, actually. Could you talk me through your monthly plans?
Receptionist: Sure thing. So, our off-peak membership is thirty-two dollars a month -- that gives you access on weekdays before four p.m. Then we have the all-day plan at forty-five dollars a month, which covers evenings and weekends as well.
Samira: Hmm, I work until five-thirty most days, so off-peak wouldn't really suit me. Let's go with the all-day membership, please.
Receptionist: Forty-five dollars, all-day plan -- got it. Normally there's a twenty-five-dollar registration fee, though we're waiving it this week for anyone joining for at least six months. Oh, and just a quick heads-up for your first workout: please bring your own padlock for the changing-room lockers, since we stopped lending keys at the front desk last month.
Samira: Good thing you mentioned that! I'll pick one up on my way home.

--- Conversation 2: Post Office ---
Clerk: Next in line, please! How can I help you today?
Daniel: Morning. I'd like to send this parcel to my nephew in Toronto, Canada. It's a wooden chess set for his birthday.
Clerk: Lovely! Let's pop it on the scale... [pause] One point eight kilograms -- nice, that keeps it just under our two-kilo small-parcel limit. Now, for Canada you have two choices: express air takes four working days, or standard tracked takes nine working days.
Daniel: Let's see... his birthday isn't until two weeks from Saturday, so nine working days gives plenty of margin. I'll take the standard tracked option, please.
Clerk: Standard tracked it is. Before I print the label, could you fill out this green customs form? Just tick the box marked "gift" at the top, list the contents, and write the approximate value.
Daniel: Sure, let me grab a pen and fill that out right over here.

--- Conversation 3: House Viewing ---
Priya: Come on through to the kitchen, Ben. As you can see, this two-bedroom flat on Elm Street gets brilliant morning light, and the landlord replaced all the windows with double glazing last year, so you barely hear the street traffic.
Ben: Wow, it really is quiet in here! The kitchen counters look brand new too. Does it come with a dishwasher, though? I only see the washing machine under the sink.
Priya: Good question -- no, there isn't a dishwasher fitted at the moment, though that empty cabinet next to the fridge has plumbing connections if you ever decide to buy a slimline model.
Ben: Okay, fair enough. And how do the utility bills work with the rent?
Priya: So, water is included in the monthly rent, while you'll set up your own accounts for electricity and heating gas. Parking on the street is permit-only, which you apply for through the city council.

--- Conversation 4: Flight Check-in ---
Agent: Good afternoon! Passport and booking reference, please? Flying to Vienna on Flight four-one-eight?
Nadia: Yes, here you go. Just checking in one suitcase today.
Agent: Let's get that on the belt... [pause] Ah, Nadia -- your bag is coming in at twenty-three point eight kilos, and the economy allowance is twenty-three kilos sharp. I can charge the fifty-dollar excess fee, or if you can trim about a kilo, you're all set.
Nadia: Oh, no -- wait, I packed two heavy hardcover textbooks right at the top! Give me ten seconds to move them into my carry-on backpack. [pause] There, how's that?
Agent: Twenty-two point one kilos -- problem solved! Now, I see you're assigned window seat fourteen-A. Would you like to keep that?
Nadia: Actually, do you happen to have an aisle seat available? I tend to get up and stretch my legs a few times during a flight, and I hate climbing over sleeping neighbors.
Agent: Let me check... yes, eighteen-C just opened up. Here's your new boarding pass -- and notice you'll be departing from Gate twelve today, even though the earlier mobile alert said Gate nine."""

L4_P2_AUDIO_SCRIPT = """Planner: Good evening, everyone, and thank you for coming out to Town Hall. I'm David Miller, Senior Transport Planner for Riverbend, and tonight I'll walk you through our "Greenways 2030" plan -- our city's biggest upgrade to cycling infrastructure in fifty years.

Let's start with an honest admission. Back in 2016, the city painted thin white bicycle lanes along several busy roads and wondered why commuter cycling barely budged. We quickly learned the answer from resident surveys: painted lines offer zero physical protection. When delivery vans park across a painted stripe or buses pass inches from your elbow, everyday commuters and parents riding with children understandably stay off their bikes.

That's why our new twenty-eight-kilometer network takes a completely different approach. Every major corridor will feature physically separated cycle tracks, buffered from motor vehicles by raised concrete curbs and narrow planted verges.

Safety at intersections has been redesigned from the ground up as well. At our twenty busiest crossings, cyclists won't have to race turning cars off the line. Instead, dedicated bike signals will trigger a five-second advance green light, letting riders clear the middle of the junction safely before motor traffic begins turning.

Now, I know one question always sparks lively debate: parking and local shops. When we proposed removing one hundred and twenty curbside parking spaces along Market Avenue to fit separated tracks, local cafe and boutique owners naturally worried that fewer car spots would hurt retail sales. We listened carefully and tested the idea first with a six-month pilot on Oak Street. Look at what actually happened: foot-traffic counters and local tax receipts showed average shop spending rose by fourteen percent, largely because cyclists made more frequent, spontaneous stops for groceries and coffee than drivers speeding past.

We're also expanding our municipal bike-share program by adding forty new docking stations across suburban neighborhoods. Notably, sixty percent of the new fleet will consist of pedal-assist electric bicycles. Our northern ridge has steep hills that discourage riders on traditional bikes, so e-bikes open cycling up to older residents and longer-distance commuters alike. Along the main river trail, we'll also install free repair stands stocked with air pumps and basic tools.

[pause] A couple of practical questions came in by email ahead of tonight's session. First, what happens when snow falls in January? Unlike our main highways -- which are salted by external contractors -- the new cycle tracks will be cleared directly by our city crew using compact municipal plows designed to fit narrow curbs. Second, how are we paying for this three-year build? Seventy percent of the budget is already secured through a national green-transport grant, with the remaining thirty percent covered by existing downtown parking revenues -- so no new local road tax is required.

Phase one breaks ground this coming spring, and our traffic engineers will monitor junction flows closely as each segment opens. Let's open the floor for questions."""

L4_P3_AUDIO_SCRIPT = """Prof. King: Right, thank you both for sending over your preliminary outlines on CRISPR gene-editing ethics. Before we narrow down the policy framework, I noticed both of you lumped quite different medical procedures together under "genetic risks." Elena, Omar -- why don't we start by drawing one essential boundary?
Elena: You mean distinguishing somatic editing from germline editing, Professor King?
Prof. King: Precisely. Somatic therapy edits cells inside a consenting adult or child and dies with that patient. Germline editing alters sperm, eggs, or early embryos, meaning every DNA change passes permanently down to future descendants. We simply cannot apply identical ethical criteria to both.
Elena: Fair point. Looking strictly at somatic therapies, I'll admit off-target DNA cuts remain a real technical concern that demands rigorous lab screening. Still, I'm cautiously optimistic. Early clinical trials using CRISPR for sickle-cell anemia have already relieved severe pain crises in patients who previously faced lifelong hospitalizations with no durable cure.
Omar: Oh, I'm with you on approved somatic treatments for devastating illnesses, Elena. My deeper objection hits when discussions drift toward germline editing. Even if molecular precision jumped to ninety-nine point nine percent tomorrow, there's a fundamental moral barrier: unborn children and future generations cannot give informed consent to irreversible edits written into their genome.
Prof. King: And consent isn't the only tension, is it? Where do you two stand on the slippery line between curing disease and "enhancing" healthy traits?
Omar: Honestly, that boundary makes me deeply uneasy. Suppose clinics first permit editing to lower cholesterol or boost viral immunity. Before long, wealthier families could pressure regulators to allow edits tied to muscle recovery, height, or cognitive traits -- turning biological luck into a luxury consumer product and widening social inequality.
Elena: See, I'm less convinced that slide is inevitable, Omar. Medical ethics committees already enforce strict thresholds for organ transplants and experimental drugs. As long as legislation limits gene editing strictly to severe, well-defined pathologies -- rather than preventive lifestyle upgrades -- I trust transparent clinical regulation can hold that line.
Prof. King: We'll definitely capture that debate in our report. Yet even when a therapy clearly targets severe disease, let's look at pricing. Several newly approved gene therapies cost well over a million dollars per single patient dose. My worry is that if breakthroughs stay priced out of reach for public hospitals and low-income regions, cutting-edge genomics could actually deepen global health inequalities instead of healing them.
Elena: That's true -- financing models matter just as much as lab safety. Interestingly, though, I feel very differently when we pivot from human patients to agriculture. Look at CRISPR edits in staple food crops like drought-tolerant rice or fungus-resistant wheat. When researchers tweak a plant's own genes to speed up traits achievable through slow conventional breeding -- without inserting DNA from unrelated species -- blanket ideological bans could seriously undermine food security in warming climates.
Omar: Actually, I agree with you completely there. Treating crop edits identically to human embryo modification makes no sense; agricultural applications should be evaluated case by case on measurable ecological safety and specific traits.
Prof. King: Good -- strong alignment on agriculture. Now, what about governance? Several scientific academies have issued voluntary pledges promising not to attempt human reproductive germline editing. Is professional self-regulation enough?
Omar: Not even close. Look back at the 2018 rogue embryo experiment -- everyone in the community had signed voluntary ethics statements, yet one isolated laboratory ignored global consensus anyway. Without binding national laws and independent statutory oversight boards carrying real penalties, voluntary guidelines are essentially toothless.
Prof. King: Well argued, Omar. So for next Wednesday's policy workshop, I'd like the two of you to put together a concise two-page briefing comparing regulatory models in three countries -- specifically the United Kingdom, Singapore, and Brazil -- paying close attention to how each country incorporates public citizen panels into its oversight decisions.
Elena: Sounds great. Omar, shall I handle the UK and Singapore citizen-assembly records while you summarize Brazil's framework?
Omar: Works for me. We'll have a draft ready by Monday afternoon."""

L4_P4_AUDIO_SCRIPT = """Dr. Nair: Welcome back, everyone. Today we're shifting from domestic monetary policy to international trade -- specifically, why global supply chains broke down so dramatically in recent years, and how firms are redesigning them for the coming decade.

To understand why a single delayed cargo ship can leave dealership lots empty across three continents, we first need to examine how global manufacturing operated from the 1990s through 2019. Back then, corporate boards prioritized razor-thin costs above everything else. Rather than paying to store spare parts in huge regional warehouses, companies adopted lean inventory models -- receiving components only hours before assembly. When shipping lanes ran like clockwork, that model generated impressive profits. When shocks arrived, however, there was almost zero cushion left in the system.

Consider the sheer physical scale of how goods actually move. People often assume high-tech products travel mostly by cargo plane. In truth, while air freight carries a notable share of goods by monetary value, roughly eighty percent of total global trade by volume travels across the oceans aboard maritime container vessels.

Because sea trade relies on geography, ships must funnel through narrow corridors -- the Suez Canal, the Panama Canal, the Strait of Malacca. Economists refer to these vulnerable corridors and congested mega-ports as critical chokepoints. When severe drought lowered water levels in Panama or a grounded vessel blocked the Suez Canal, alternative routes around southern Africa added ten to fourteen days of fuel and crew costs overnight.

What surprised many analysts wasn't just port queues, though -- it was extreme component interdependence. You might build ninety-nine percent of a modern car on schedule, yet a shortage of a single tiny component -- namely a specialized semiconductor microchip costing less than five dollars -- can freeze an entire multibillion-dollar assembly line for weeks.

Of course, physical bottlenecks rarely stay contained inside factories. When vital components stall at ports and freight rates quadruple, producers either absorb losses or pass higher costs down to consumers -- triggering rapid price inflation across groceries, electronics, and household appliances.

Even more intriguing is a behavioral distortion supply-chain theorists call the bullwhip effect. Suppose retail shoppers increase their demand for bicycles by just five percent. Fearing shortages, retailers order ten percent more from wholesalers; wholesalers panic and order twenty percent extra from factories; and factories double raw aluminum orders. A tiny ripple at the checkout counter cracks like a whip further up the supply chain, turning mild shortages into chaotic cycles of scarcity followed by bloated gluts.

So, how are global businesses adapting today? The overarching shift is a move away from pure cost efficiency toward operational resilience -- accepting slightly higher buffer costs in exchange for reliable continuity.

Two geographical strategies dominate boardroom discussions right now. First, rather than shipping parts halfway across the Pacific from distant low-wage hubs, many North American and European firms are practicing nearshoring -- relocating assembly plants and key suppliers to neighboring or nearby countries with shorter transit times. Second, instead of buying ninety percent of a material from a single low-cost factory, procurement teams increasingly rely on diversification, splitting contracts across multiple suppliers in distinct regions so a regional storm or factory fire cannot paralyze production.

Technology is playing an equally decisive role inside ports and warehouses. Historically, shippers often lost track of containers once vessels left coastal radar. Today, smart shipping crates equipped with satellite tracking continuously report exact coordinates, internal humidity, and temperature in real time, letting logistics managers reroute perishable cargo before delays turn catastrophic.

Finally, governments and port operators are investing heavily in port automation -- deploying AI-assisted crane scheduling, autonomous yard vehicles, and digital customs clearance to clear unloading bottlenecks during peak shipping seasons. Next lecture, we'll examine the labor and environmental trade-offs of this new supply-chain map. Thanks for your attention!"""

# ======================================================================
# LISTENING MOCK TEST 3 (CEFR Multilevel - 35 Questions)
# ======================================================================

LISTENING_MOCK_3_PARTS = [
    (1, 'Part 1: Everyday Conversations', """--- Conversation 1: Doctor Appointment ---
Receptionist: Good morning, Meadowbrook Medical Clinic, Sarah speaking. How can I help you today?
Liam: Oh, hi Sarah. Um, my name is Liam Carter, and I'd like to book an appointment with Dr. Patel, if possible. I've had a stubborn cough for nearly ten days now.
Receptionist: Of course, Mr. Carter. Let me pull up Dr. Patel's schedule... [pause] Right, let's see. He has an opening on Tuesday morning at ten-thirty. Would that work for you?
Liam: Ah, Tuesday's tricky for me -- I'm teaching a workshop until noon. Anything later in the week, maybe Wednesday?
Receptionist: Wednesday is completely booked, I'm afraid. Wait -- how about Thursday afternoon at two-fifteen? Someone just rescheduled that slot.
Liam: Thursday at two-fifteen? Yes, that's ideal. Thank you.
Receptionist: Great, I've put you down for Thursday. Oh, one quick thing before you go -- our records show you take mild allergy tablets occasionally. Please make sure you bring your current prescription with you so Dr. Patel can check the dosage.
Liam: Will do, I'll pop it in my bag tonight. Thanks for your help!
Receptionist: You're very welcome. See you then.

--- Conversation 2: Train Ticket ---
Clerk: Next please! Morning, where are you heading today?
Maya: Hi there. I need a return ticket to Bristol, please -- coming back tomorrow evening.
Clerk: Sure. Let's check the departures... Well, there's a ten-forty-five train, though you'd have to change at Reading. Or there's a direct one leaving at eleven-twenty.
Maya: Oh, direct sounds much easier with my suitcase. How much is that?
Clerk: For an off-peak return, the standard fare is thirty-four pounds... um, unless you happen to have a student railcard?
Maya: Yes! Hang on, let me find it in my wallet... here you go.
Clerk: Perfect, that brings it down to twenty-eight pounds. Let me print that for you. [pause] Here are your tickets. Now, the Bristol train normally departs from Platform four, wait -- let me glance at the live board behind me. Ah, good thing I checked! Today there's track maintenance, so it's leaving from Platform seven instead.
Maya: Platform seven, got it. Thanks so much!
Clerk: Have a pleasant trip.

--- Conversation 3: Campus Tour ---
Hannah: Welcome to Northbridge University, everyone! I'm Hannah, a third-year architecture student, and I'll be showing you around today. Feel free to interrupt with questions.
Tariq: Hi Hannah, I'm Tariq. Is that big brick building across the quad the main library?
Hannah: Good eye -- yes, that's the historic Old Library. Normally it's packed with students, um, though right now you can't actually go inside because it's undergoing major roof and electrical renovation until November. In the meantime, all study desks and borrowing services have moved to the Science Annex.
Tariq: Right, makes sense. What about sports facilities? I saw the gym brochure online.
Hannah: Oh, the Sports Complex is just past those trees! Full-time students get free access to the fitness studio and the twenty-five-meter indoor swimming pool just by tapping their ID card. The only thing with an extra charge is the indoor climbing wall, which costs a small fee per semester to cover safety gear and instructors.
Tariq: Nice -- good to know before I pack my climbing shoes!

--- Conversation 4: Restaurant Reservation ---
Marco: Good afternoon, Harbor Bistro, Marco speaking.
Elena: Hi Marco, it's Elena Brooks calling. I have a reservation for six people this Friday at seven o'clock, and I was hoping to push it back a little -- maybe to seven-forty-five?
Marco: Let me check our Friday book... [pause] Seven-forty-five for six... yes, we can certainly adjust that. May I ask if it's just a schedule change, or do you need a larger table too?
Elena: Still six of us, actually. Two friends are coming down from Manchester, and their train arrives later than expected, so seven was cutting it too close.
Marco: Completely understandable. Now, you originally requested our garden terrace, didn't you? Um, to be honest, the weather forecast is calling for strong coastal winds on Friday evening, so it might get chilly out there. I'd strongly recommend switching to an indoor table by the front window -- it's quiet and still has a lovely harbor view.
Elena: Oh, thank you for flagging that! Window indoors sounds much better. Also, one of our guests has a severe peanut allergy, just so the kitchen knows.
Marco: Noted on your booking, Ms. Brooks. We'll see you Friday at seven-forty-five!""", [
        ('gap_fill', 'Questions 1-4: Complete the notes below. Write ONE WORD AND/OR A NUMBER for each answer.\nQuestions 5-8: Choose the correct letter, a, b, or c.', [
            (1, 'Booked appointment day with Dr. Patel: _______', None, 'Thursday', 'A2'),
            (2, 'Liam must bring his current _______ to the appointment.', None, 'prescription', 'B1'),
            (3, 'Ticket price with a student railcard: _______ pounds', None, '28', 'A2'),
            (4, 'Bristol train departure point: Platform _______', None, '7', 'A2'),
        ]),
        ('mcq', 'Choose the correct answer A, B or C.', [
            (5, 'Why can students not use the Old Library building at the moment?', abc('It is reserved exclusively for science staff.', 'It is closed for roof and electrical renovations.', 'It has run out of available study desks.'), 'b', 'B1'),
            (6, 'Which campus sports facility requires an additional fee for full-time students?', abc('The twenty-five-meter swimming pool', 'The main fitness studio', 'The indoor climbing wall'), 'c', 'B1'),
            (7, 'Why does Elena ask to move her restaurant booking to 7:45 p.m.?', abc('Two guests are arriving late by train from Manchester.', 'The restaurant kitchen is busy at 7:00 p.m.', 'She wants to wait until the wind dies down.'), 'a', 'B1'),
            (8, 'What seating option does Marco suggest for Friday evening?', abc('A table outside on the garden terrace', 'A large table in a private dining room', 'An indoor table beside the front window'), 'c', 'B1'),
        ]),
    ]),
    (2, 'Part 2: Museum Curator Talk', """Curator: Good afternoon, everyone, and welcome to the West Gallery preview of our newest exhibition, "Fired in Time: Daily Life and Trade in Bronze Age Pottery." My name is Dr. Claire Bennett, and I'm the senior curator here at the City Archaeological Museum.

Before we walk among the display cases, let me share a few surprises hidden inside these clay vessels. Today's exhibition brings together over one hundred and forty ceramic objects dating roughly from 2400 to 1600 BCE, excavated from ancient settlements across southern Central Asia and Mesopotamia.

Now, when visitors picture archaeology, they often imagine dazzling gold crowns or unbroken royal vases. In reality, archaeologists get far more excited about piles of broken pottery fragments. Why? Well, unlike bronze tools or silver coins, fired clay cannot be melted down and reused, and it doesn't rust away in damp soil. That means broken shards survive for thousands of years, giving us an unbroken timeline of ordinary household life.

If you look closely at the first case on your left, you'll notice a dramatic shift in craftsmanship. Earlier pots were coiled slowly by hand, leaving slight irregularities in thickness. Around 2200 BCE, however, workshops adopted the fast potter's wheel, allowing artisans to throw thin, symmetrical walls in a fraction of the time. Even more impressive were their two-chamber updraft kilns. By burning fuel in a lower pit and letting hot air rise into a sealed upper chamber, potters kept ash and dark smoke completely away from the clay -- which is why these bowls have such clean, pale cream surfaces rather than soot stains.

For decades, scholars assumed these plain, undecorated storage jars were strictly local kitchenware. Yet recent chemical residue tests inside the porous clay turned that assumption upside down. Micro-traces of sesame oil, fermented barley, and wild pistachio resin show that modest jars like these actually carried valued goods hundreds of kilometers along early overland caravan routes. Notice, by the way, the deep reddish decoration on several pieces -- that comes from natural iron-oxide slip; vibrant cobalt blue glazes wouldn't appear in this region until many centuries later.

[pause] You might wonder how our conservation team reassembles shattered jars like the tall amphora in the center. A common misconception is that museums cement pieces together with permanent industrial glue so they never fall apart again. In truth, we never use permanent adhesives. Conservators apply a gentle, reversible solution so future researchers with better tools can safely separate and re-examine individual fragments.

Right, just a couple of practical notes before you explore. The exhibition remains open through the fifteenth of October. Audio guides -- with commentary on thirty highlight objects -- are included completely free with your admission ticket at the main desk. If you'd like to try shaping clay on a traditional kick-wheel yourself, our weekend workshops run Saturdays and Sundays, though spaces are capped at fifteen people, so please book your spot on our website ahead of time rather than waiting until arrival. Thank you, and enjoy the gallery!""", [
        ('mcq', 'Choose the correct answer A, B or C.', [
            (9, 'According to the curator, why are broken pottery shards especially valuable to archaeologists?', abc('They are light enough to carry back to museum labs easily.', 'Clay neither rusts in soil nor gets melted down for reuse.', 'Broken rims usually carry dates stamped by royal officials.'), 'b', 'B1'),
            (10, 'What advantage did two-chamber updraft kilns offer Bronze Age potters?', abc('They kept smoke and ash away from the clay surfaces.', 'They allowed pots to be fired using half as much fuel.', 'They produced bright cobalt blue glazes consistently.'), 'a', 'B2'),
            (11, 'What did chemical residue analysis of plain storage jars demonstrate?', abc('They were reserved solely for royal temple offerings.', 'They transported traded goods like sesame oil and barley.', 'They were coated internally with iron-oxide pigments.'), 'b', 'B2'),
            (12, 'What must visitors do to attend a weekend clay workshop?', abc('Sign up at the main entrance desk on the morning of the session', 'Purchase a special ticket that includes a paid audio guide', 'Book a limited spot on the museum website in advance'), 'c', 'B1'),
        ]),
        ('tfng', 'Do the statements agree with the speaker? True, False or Not Given.', [
            (13, 'The exhibition displays more than 140 ceramic objects from the Bronze Age.', TFNG, 'true', 'B1'),
            (14, 'Museum conservators bond broken pots together using permanent industrial glue.', TFNG, 'false', 'B2'),
            (15, 'Most of the wheeled vessels in the gallery were crafted by female potters.', TFNG, 'ng', 'B2'),
            (16, 'Visitors must pay an additional fee to borrow an exhibition audio guide.', TFNG, 'false', 'B1'),
        ]),
    ]),
    (3, 'Part 3: Academic Discussion', """Prof. Harrison: Come on in, Maya and Leo. Have a seat. So, how is your seminar presentation on urban renewable energy coming along?
Maya: Well, Professor Harrison, we've gathered solid data on falling solar panel prices over the last decade... um, actually, when I reviewed your notes on my first draft yesterday, I realized a major gap. While I showed how cheap panels have become in summer, I completely overlooked seasonal intermittency -- why solar output drops sharply right when northern cities hit peak winter heating demand.
Prof. Harrison: Good catch, Maya. Addressing that winter gap early will make your argument far more credible. Leo, you were looking into grid storage, right? Can utility-scale lithium-ion batteries solve that seasonal problem?
Leo: Honestly, after digging into the cost models, I don't think they can. Lithium-ion prices have certainly fallen, and battery parks are fantastic at smoothing out hour-to-hour fluctuations -- say, storing midday sun for the evening rush. But if you try using lithium-ion banks to bridge a gloomy, windless two-week stretch in January, the sheer volume of cells required becomes wildly uneconomical.
Prof. Harrison: Exactly. It's a classic distinction between power duration and seasonal backup. What about pumped-storage hydroelectricity? People often propose pumping water uphill into reservoirs when power is cheap.
Leo: Well, it's reliable and lasts for decades...
Prof. Harrison: True, it's our oldest large-scale storage technology. Still, I'd caution against treating it as a universal answer. You need two steep reservoirs at different elevations, plus an abundant water supply -- so suitable geographic locations are scarce, and flooding river valleys raises serious ecological concerns.
Maya: That actually connects to what Leo and I debated regarding green hydrogen. At first I was skeptical because splitting water with electricity wastes a chunk of energy compared to sending power straight through wires.
Leo: Right, and I completely agree it makes no sense for everyday passenger cars -- batteries win there easily. Still, Maya and I reached the same conclusion in the end: for sectors like steelmaking and ocean shipping, where heavy batteries aren't practical, green hydrogen is probably unavoidable.
Prof. Harrison: That's a very mature nuance -- matching the energy carrier to the sector rather than picking one silver bullet. Leo, did anything surprise you while reviewing wind energy trends?
Leo: Definitely offshore wind. I'd assumed deep-water floating turbines were still purely experimental prototypes sitting in engineering labs. Seeing full-scale commercial floating arrays already supplying coastal towns in Scotland and Norway genuinely caught me off guard.
Prof. Harrison: Yes, deep-water engineering has moved faster than many forecasts predicted. Now, thinking structurally -- what do you two believe is the single biggest bottleneck slowing renewable deployment right now?
Maya: Lack of private investment capital?
Leo: Or shortages of raw minerals like copper and neodymium?
Prof. Harrison: Those are real pressures, certainly, yet neither is the primary brake today. Capital is actually pouring in, and turbine factories are scaling up. The sharpest bottleneck is aging transmission grids that weren't built for decentralized power, combined with multi-year permitting queues holding up new wind and solar connections.
Maya: Ah, that links directly to my section on neighborhood microgrids! What stands out to me isn't cost savings -- microgrids definitely don't slash upfront equipment bills for homeowners. Instead, when severe storms knock down regional transmission lines, a local microgrid paired with community batteries can isolate itself safely and keep clinics, water pumps, and emergency shelters powered during wider blackouts.
Prof. Harrison: Well put. Now, before next Tuesday's seminar, your slide deck looks a bit long at thirty-two slides. What are you planning to tighten?
Maya: I was wondering if we should drop the policy recommendations entirely?
Prof. Harrison: Keep the policy recommendations -- just keep them concise.
Leo: How about trimming the historical background slides on 1970s energy crises? That would free up five minutes to walk through two concrete grid-upgrade case studies, maybe Denmark and Texas.
Maya: Yes, cutting the history section works way better. Let's do that -- if you pull the Texas grid figures tonight, I'll map out the Danish interconnectors.
Prof. Harrison: Sounds like a solid plan. See you both next Tuesday.""", [
        ('mcq', 'Choose the correct answer A, B or C.', [
            (17, 'What weakness did Maya notice in her initial draft about solar power?', abc('Her statistics on panel manufacturing prices were outdated.', 'She failed to address seasonal drops in winter solar output.', 'She ignored rooftop installations in northern cities.'), 'b', 'B2'),
            (18, 'What conclusion does Leo draw about utility-scale lithium-ion batteries?', abc('They suit short-term balancing better than multi-week seasonal storage.', 'They lose storage capacity too quickly in cold coastal climates.', 'They are less reliable than burning natural gas during evening peaks.'), 'a', 'B2'),
            (19, 'Why does Professor Harrison warn against viewing pumped-storage hydro as a universal fix?', abc('Operating older reservoir pumps consumes too much grid power.', 'Suitable elevation sites are limited and flood river ecosystems.', 'Maintenance crews rarely have training to manage water turbines.'), 'b', 'B2'),
            (20, 'How do Maya and Leo agree to frame green hydrogen in their presentation?', abc('As an impractical technology due to energy loss during electrolysis', 'As the cleanest replacement for batteries in passenger vehicles', 'As a necessary option mainly for heavy sectors like steel and shipping'), 'c', 'C1'),
            (21, 'What surprised Leo while researching wind power developments?', abc('Commercial floating offshore wind arrays are already supplying towns.', 'Offshore wind turbines cost less to install than inland wind farms.', 'Coastal communities rarely object to deep-water wind projects.'), 'a', 'B2'),
            (22, 'According to Professor Harrison, what is the main bottleneck delaying renewable energy projects?', abc('Reluctance among private investors to fund clean power', 'Aging transmission grids alongside lengthy permitting queues', 'Global shortages of copper and specialized turbine metals'), 'b', 'C1'),
            (23, 'What specific benefit of neighborhood microgrids does Maya emphasize?', abc('They reduce upfront hardware expenses for individual homeowners.', 'They eliminate the need for community-level battery banks.', 'They can keep essential local services running during major blackouts.'), 'c', 'B2'),
            (24, "What do Maya and Leo decide to change before next Tuesday's seminar?", abc('Cut historical background slides to add two grid-upgrade case studies', 'Remove the policy recommendations section to stay within time', 'Replace the Danish interconnector data with residential solar charts'), 'a', 'C1'),
        ]),
    ]),
    (4, 'Part 4: University Lecture', """Dr. Vance: Good morning, everyone. Please settle down -- let's dive straight into today's lecture on the neuroscience of memory and learning.

Have you ever spent four hours highlighting a textbook, felt completely confident the night before an exam, and then drawn a total blank the moment you turned over the test paper? If so, your brain wasn't broken -- you simply bumped up against the limits of how biological memory actually works.

Let's start with short-term working memory -- the mental scratchpad you use to hold a phone number or follow a multi-step instruction. Back in 1956, psychologist George Miller famously proposed that working memory holds roughly seven items, plus or minus two. Wait -- before you write down seven, modern cognitive experiments led by Nelson Cowan showed that Miller's participants were secretly grouping digits together. When you prevent mental rehearsal, the core capacity of working memory is actually closer to four independent items. Just four!

Of course, we constantly bypass that narrow limit through a trick called chunking. Think about how you remember a long string of letters like F-B-I-U-S-A-B-B-C: nine random letters overwhelm working memory, yet grouped into three familiar acronyms -- FBI, USA, BBC -- they take up only three slots. Chunking packages scattered details into meaningful units so your scratchpad can handle complex ideas.

Now, how do fleeting thoughts turn into durable knowledge? Here we have to look deep inside the temporal lobe at a seahorse-shaped structure called the hippocampus. While the nearby amygdala tags experiences with emotional urgency, the hippocampus acts as a temporary indexing hub, binding sights, sounds, and concepts together so they can gradually be stored across the outer cerebral cortex.

Crucially, that transfer doesn't finish while you're sitting in a lecture hall. Much of the heavy lifting happens overnight. During deep slow-wave sleep, neurons in the hippocampus literally replay the day's firing patterns at high speed -- a biological process neuroscientists call memory consolidation. Pulling an all-nighter before a final exam doesn't merely leave you tired; it physically cuts off the consolidation window your brain needed to stabilize what you studied.

Emotion and stress also reshape recall in surprising ways. A brief burst of adrenaline right after an event can sharpen attention, yet chronic, ongoing stress does the exact opposite. Prolonged stress floods the bloodstream with the hormone cortisol, which binds to receptors in the hippocampus and actively disrupts both memory formation and retrieval. That explains why extreme test anxiety can freeze recall of material you genuinely knew the evening before.

So, what study habits actually align with brain biology? Let's contrast what feels easy with what truly builds lasting circuits. When students passively re-read notes or highlight pages three times in a row, the text looks increasingly familiar. Cognitive psychologists warn that this creates an illusion of fluency -- you mistake smooth recognition for real mastery.

To replace passive recognition with durable memory, the brain needs effortful retrieval practice. Every time you close your book and force yourself to recall a definition or solve a blank problem from scratch, you send a signal along those neural pathways that the information matters and must be reinforced.

Timing matters just as much as effort. Reviewing material in shorter bursts spaced out across several days consistently outperforms massed cramming the night before an assessment, even when total study hours are identical. Equally powerful is a technique called interleaving. Instead of practicing twenty identical algebra problems in a single block, interleaving mixes different problem types within one study session -- forcing your brain to identify which strategy fits each problem before solving it.

Finally, don't neglect what happens away from your desk. Research shows physical movement directly primes learning circuits. Some earlier studies tested forty-five-minute workouts, yet recent trials indicate that just twenty minutes of moderate aerobic exercise -- like brisk cycling or walking shortly after learning -- significantly improves delayed retention. Why? Moderate exercise elevates growth factors that nourish neurons and support synaptic plasticity, the brain's remarkable capacity to strengthen and rewire its connections throughout life.

Next week, we'll examine what happens when those memory circuits break down in clinical conditions. Have a great afternoon.""", [
        ('gap_fill', 'Questions 25-35: Complete the lecture notes below. Write ONE WORD AND/OR A NUMBER for each answer.', [
            (25, 'Without mental rehearsal, core working memory holds about _______ items.', None, '4', 'B2'),
            (26, 'Grouping separate details into larger meaningful units is called _______.', None, 'chunking', 'B2'),
            (27, 'New experiences are indexed for long-term storage by the _______.', None, 'hippocampus', 'B2'),
            (28, 'During deep sleep, neural replay drives memory _______.', None, 'consolidation', 'B2'),
            (29, 'Prolonged stress disrupts recall through elevated levels of _______.', None, 'cortisol', 'B2'),
            (30, 'Repeated passive reading often produces an illusion of _______.', None, 'fluency', 'B2'),
            (31, 'Forcing the brain to pull answers from memory is known as _______ practice.', None, 'retrieval', 'B2'),
            (32, 'Spacing study across days works far better than _______ before a test.', None, 'cramming', 'C1'),
            (33, 'Alternating between different problem types in one session is termed _______.', None, 'interleaving', 'C1'),
            (34, 'Just _______ minutes of moderate aerobic exercise after study aids retention.', None, '20', 'B2'),
            (35, 'Physical activity elevates growth proteins that enhance synaptic _______.', None, 'plasticity', 'C1'),
        ]),
    ]),
]


# ======================================================================
# LISTENING MOCK TEST 4 (CEFR Multilevel - 35 Questions)
# ======================================================================

LISTENING_MOCK_4_PARTS = [
    (1, 'Part 1: Everyday Conversations', """--- Conversation 1: Gym Membership ---
Receptionist: Hi there! Welcome to Peak Fitness Center. Are you looking to sign up today, or just taking a look around?
Samira: Hi! I'm hoping to join, actually. Could you talk me through your monthly plans?
Receptionist: Sure thing. So, our off-peak membership is thirty-two dollars a month -- that gives you access on weekdays before four p.m. Then we have the all-day plan at forty-five dollars a month, which covers evenings and weekends as well.
Samira: Hmm, I work until five-thirty most days, so off-peak wouldn't really suit me. Let's go with the all-day membership, please.
Receptionist: Forty-five dollars, all-day plan -- got it. Normally there's a twenty-five-dollar registration fee, though we're waiving it this week for anyone joining for at least six months. Oh, and just a quick heads-up for your first workout: please bring your own padlock for the changing-room lockers, since we stopped lending keys at the front desk last month.
Samira: Good thing you mentioned that! I'll pick one up on my way home.

--- Conversation 2: Post Office ---
Clerk: Next in line, please! How can I help you today?
Daniel: Morning. I'd like to send this parcel to my nephew in Toronto, Canada. It's a wooden chess set for his birthday.
Clerk: Lovely! Let's pop it on the scale... [pause] One point eight kilograms -- nice, that keeps it just under our two-kilo small-parcel limit. Now, for Canada you have two choices: express air takes four working days, or standard tracked takes nine working days.
Daniel: Let's see... his birthday isn't until two weeks from Saturday, so nine working days gives plenty of margin. I'll take the standard tracked option, please.
Clerk: Standard tracked it is. Before I print the label, could you fill out this green customs form? Just tick the box marked "gift" at the top, list the contents, and write the approximate value.
Daniel: Sure, let me grab a pen and fill that out right over here.

--- Conversation 3: House Viewing ---
Priya: Come on through to the kitchen, Ben. As you can see, this two-bedroom flat on Elm Street gets brilliant morning light, and the landlord replaced all the windows with double glazing last year, so you barely hear the street traffic.
Ben: Wow, it really is quiet in here! The kitchen counters look brand new too. Does it come with a dishwasher, though? I only see the washing machine under the sink.
Priya: Good question -- no, there isn't a dishwasher fitted at the moment, though that empty cabinet next to the fridge has plumbing connections if you ever decide to buy a slimline model.
Ben: Okay, fair enough. And how do the utility bills work with the rent?
Priya: So, water is included in the monthly rent, while you'll set up your own accounts for electricity and heating gas. Parking on the street is permit-only, which you apply for through the city council.

--- Conversation 4: Flight Check-in ---
Agent: Good afternoon! Passport and booking reference, please? Flying to Vienna on Flight four-one-eight?
Nadia: Yes, here you go. Just checking in one suitcase today.
Agent: Let's get that on the belt... [pause] Ah, Nadia -- your bag is coming in at twenty-three point eight kilos, and the economy allowance is twenty-three kilos sharp. I can charge the fifty-dollar excess fee, or if you can trim about a kilo, you're all set.
Nadia: Oh, no -- wait, I packed two heavy hardcover textbooks right at the top! Give me ten seconds to move them into my carry-on backpack. [pause] There, how's that?
Agent: Twenty-two point one kilos -- problem solved! Now, I see you're assigned window seat fourteen-A. Would you like to keep that?
Nadia: Actually, do you happen to have an aisle seat available? I tend to get up and stretch my legs a few times during a flight, and I hate climbing over sleeping neighbors.
Agent: Let me check... yes, eighteen-C just opened up. Here's your new boarding pass -- and notice you'll be departing from Gate twelve today, even though the earlier mobile alert said Gate nine.""", [
        ('gap_fill', 'Questions 1-4: Complete the notes below. Write ONE WORD AND/OR A NUMBER for each answer.\nQuestions 5-8: Choose the correct letter, a, b, or c.', [
            (1, 'Monthly fee for the all-day gym plan: _______ dollars', None, '45', 'A2'),
            (2, 'New members must bring their own _______ for the lockers.', None, 'padlock', 'B1'),
            (3, 'Delivery time for standard tracked shipping to Canada: _______ working days', None, '9', 'A2'),
            (4, "Daniel must tick 'gift' on the green _______ form.", None, 'customs', 'B1'),
        ]),
        ('mcq', 'Choose the correct answer A, B or C.', [
            (5, 'Which kitchen appliance is missing from the Elm Street flat?', abc('A washing machine', 'A dishwasher', 'A refrigerator'), 'b', 'B1'),
            (6, 'Which bill is already covered by the monthly rent?', abc('Water', 'Electricity', 'Heating gas'), 'a', 'B1'),
            (7, 'How does Nadia bring her suitcase under the baggage weight limit?', abc('She pays an extra fee at the check-in desk.', 'She wears her heavy winter coat on board.', 'She transfers two books into her backpack.'), 'c', 'B1'),
            (8, 'Why does Nadia ask the airline agent for an aisle seat?', abc('She likes getting up to walk around during flights.', 'She wants easier access to overhead luggage bins.', 'She finds window seats too cold.'), 'a', 'B1'),
        ]),
    ]),
    (2, 'Part 2: City Planner Presentation', """Planner: Good evening, everyone, and thank you for coming out to Town Hall. I'm David Miller, Senior Transport Planner for Riverbend, and tonight I'll walk you through our "Greenways 2030" plan -- our city's biggest upgrade to cycling infrastructure in fifty years.

Let's start with an honest admission. Back in 2016, the city painted thin white bicycle lanes along several busy roads and wondered why commuter cycling barely budged. We quickly learned the answer from resident surveys: painted lines offer zero physical protection. When delivery vans park across a painted stripe or buses pass inches from your elbow, everyday commuters and parents riding with children understandably stay off their bikes.

That's why our new twenty-eight-kilometer network takes a completely different approach. Every major corridor will feature physically separated cycle tracks, buffered from motor vehicles by raised concrete curbs and narrow planted verges.

Safety at intersections has been redesigned from the ground up as well. At our twenty busiest crossings, cyclists won't have to race turning cars off the line. Instead, dedicated bike signals will trigger a five-second advance green light, letting riders clear the middle of the junction safely before motor traffic begins turning.

Now, I know one question always sparks lively debate: parking and local shops. When we proposed removing one hundred and twenty curbside parking spaces along Market Avenue to fit separated tracks, local cafe and boutique owners naturally worried that fewer car spots would hurt retail sales. We listened carefully and tested the idea first with a six-month pilot on Oak Street. Look at what actually happened: foot-traffic counters and local tax receipts showed average shop spending rose by fourteen percent, largely because cyclists made more frequent, spontaneous stops for groceries and coffee than drivers speeding past.

We're also expanding our municipal bike-share program by adding forty new docking stations across suburban neighborhoods. Notably, sixty percent of the new fleet will consist of pedal-assist electric bicycles. Our northern ridge has steep hills that discourage riders on traditional bikes, so e-bikes open cycling up to older residents and longer-distance commuters alike. Along the main river trail, we'll also install free repair stands stocked with air pumps and basic tools.

[pause] A couple of practical questions came in by email ahead of tonight's session. First, what happens when snow falls in January? Unlike our main highways -- which are salted by external contractors -- the new cycle tracks will be cleared directly by our city crew using compact municipal plows designed to fit narrow curbs. Second, how are we paying for this three-year build? Seventy percent of the budget is already secured through a national green-transport grant, with the remaining thirty percent covered by existing downtown parking revenues -- so no new local road tax is required.

Phase one breaks ground this coming spring, and our traffic engineers will monitor junction flows closely as each segment opens. Let's open the floor for questions.""", [
        ('mcq', 'Choose the correct answer A, B or C.', [
            (9, "Why did Riverbend's 2016 painted bike lanes fail to boost commuter cycling?", abc('They were placed on quiet side streets far from offices.', 'Painted stripes offered no physical protection from vehicles.', 'Riders had to buy permits to use central lanes.'), 'b', 'B1'),
            (10, 'What happened during the six-month cycling trial on Oak Street?', abc('Average customer spending at local shops increased.', 'Delivery vans abandoned the neighborhood completely.', 'Street parking complaints doubled among residents.'), 'a', 'B2'),
            (11, 'Why will most new shared city bikes feature pedal-assist electric motors?', abc('Standard bikes wear out faster on paved river paths.', 'Electric bikes help commuters climb steep northern hills.', 'Battery suppliers funded half of the docking stations.'), 'b', 'B2'),
            (12, 'How is the city funding the three-year Greenways expansion?', abc('Through a new local fuel surcharge for drivers', 'Entirely through loans from private transport firms', 'Mostly via a national grant plus downtown parking income'), 'c', 'B2'),
        ]),
        ('tfng', 'Do the statements agree with the speaker? True, False or Not Given.', [
            (13, 'Dedicated bike signals at major junctions will give cyclists a five-second head start.', TFNG, 'true', 'B1'),
            (14, 'Shop owners on Market Avenue immediately welcomed the loss of curbside parking spaces.', TFNG, 'false', 'B2'),
            (15, 'Private contractors will be hired to clear winter snow from the new cycle tracks.', TFNG, 'false', 'B2'),
            (16, 'City officials forecast that cycling collisions will drop by half in the first year.', TFNG, 'ng', 'B2'),
        ]),
    ]),
    (3, 'Part 3: Academic Discussion', """Prof. King: Right, thank you both for sending over your preliminary outlines on CRISPR gene-editing ethics. Before we narrow down the policy framework, I noticed both of you lumped quite different medical procedures together under "genetic risks." Elena, Omar -- why don't we start by drawing one essential boundary?
Elena: You mean distinguishing somatic editing from germline editing, Professor King?
Prof. King: Precisely. Somatic therapy edits cells inside a consenting adult or child and dies with that patient. Germline editing alters sperm, eggs, or early embryos, meaning every DNA change passes permanently down to future descendants. We simply cannot apply identical ethical criteria to both.
Elena: Fair point. Looking strictly at somatic therapies, I'll admit off-target DNA cuts remain a real technical concern that demands rigorous lab screening. Still, I'm cautiously optimistic. Early clinical trials using CRISPR for sickle-cell anemia have already relieved severe pain crises in patients who previously faced lifelong hospitalizations with no durable cure.
Omar: Oh, I'm with you on approved somatic treatments for devastating illnesses, Elena. My deeper objection hits when discussions drift toward germline editing. Even if molecular precision jumped to ninety-nine point nine percent tomorrow, there's a fundamental moral barrier: unborn children and future generations cannot give informed consent to irreversible edits written into their genome.
Prof. King: And consent isn't the only tension, is it? Where do you two stand on the slippery line between curing disease and "enhancing" healthy traits?
Omar: Honestly, that boundary makes me deeply uneasy. Suppose clinics first permit editing to lower cholesterol or boost viral immunity. Before long, wealthier families could pressure regulators to allow edits tied to muscle recovery, height, or cognitive traits -- turning biological luck into a luxury consumer product and widening social inequality.
Elena: See, I'm less convinced that slide is inevitable, Omar. Medical ethics committees already enforce strict thresholds for organ transplants and experimental drugs. As long as legislation limits gene editing strictly to severe, well-defined pathologies -- rather than preventive lifestyle upgrades -- I trust transparent clinical regulation can hold that line.
Prof. King: We'll definitely capture that debate in our report. Yet even when a therapy clearly targets severe disease, let's look at pricing. Several newly approved gene therapies cost well over a million dollars per single patient dose. My worry is that if breakthroughs stay priced out of reach for public hospitals and low-income regions, cutting-edge genomics could actually deepen global health inequalities instead of healing them.
Elena: That's true -- financing models matter just as much as lab safety. Interestingly, though, I feel very differently when we pivot from human patients to agriculture. Look at CRISPR edits in staple food crops like drought-tolerant rice or fungus-resistant wheat. When researchers tweak a plant's own genes to speed up traits achievable through slow conventional breeding -- without inserting DNA from unrelated species -- blanket ideological bans could seriously undermine food security in warming climates.
Omar: Actually, I agree with you completely there. Treating crop edits identically to human embryo modification makes no sense; agricultural applications should be evaluated case by case on measurable ecological safety and specific traits.
Prof. King: Good -- strong alignment on agriculture. Now, what about governance? Several scientific academies have issued voluntary pledges promising not to attempt human reproductive germline editing. Is professional self-regulation enough?
Omar: Not even close. Look back at the 2018 rogue embryo experiment -- everyone in the community had signed voluntary ethics statements, yet one isolated laboratory ignored global consensus anyway. Without binding national laws and independent statutory oversight boards carrying real penalties, voluntary guidelines are essentially toothless.
Prof. King: Well argued, Omar. So for next Wednesday's policy workshop, I'd like the two of you to put together a concise two-page briefing comparing regulatory models in three countries -- specifically the United Kingdom, Singapore, and Brazil -- paying close attention to how each country incorporates public citizen panels into its oversight decisions.
Elena: Sounds great. Omar, shall I handle the UK and Singapore citizen-assembly records while you summarize Brazil's framework?
Omar: Works for me. We'll have a draft ready by Monday afternoon.""", [
        ('mcq', 'Choose the correct answer A, B or C.', [
            (17, 'What fundamental distinction does Professor King highlight at the start of the meeting?', abc('The price gap between academic labs and private biotech firms', 'The difference between non-heritable and heritable genetic edits', 'The legal rules separating animal trials from human trials'), 'b', 'B2'),
            (18, 'Why is Elena cautiously positive about somatic gene therapy?', abc('Early trials have already brought major relief for sickle-cell patients.', 'Modern CRISPR tools have eliminated all unintended DNA mutations.', 'Treatments can now be delivered as simple oral tablets.'), 'a', 'B2'),
            (19, "What is Omar's primary ethical objection to human germline editing?", abc('Hospitals lack staff trained to store embryonic samples safely.', 'Health insurers refuse to fund multi-generational clinical follow-ups.', 'Future descendants cannot give consent to permanent DNA changes.'), 'c', 'C1'),
            (20, "How do Omar and Elena differ over preventing 'enhancement' uses of gene editing?", abc('Omar supports cosmetic edits, whereas Elena wants a total moratorium.', 'Omar fears a slide toward inequality, while Elena trusts strict medical rules.', 'Both agree preventive immunity edits should be banned worldwide.'), 'b', 'C1'),
            (21, 'What concern does Professor King express regarding million-dollar approved gene therapies?', abc('High costs could widen global healthcare disparities.', 'Strict price caps may discourage young scientists from entering genomics.', 'Patents expire before public clinics approve treatment protocols.'), 'a', 'B2'),
            (22, 'What consensus do Elena and Omar reach about gene editing in staple crops?', abc('Agricultural editing requires the same strict bans as human embryo editing.', 'Food crops should only be modified through conventional cross-breeding.', 'Crop edits should be assessed case by case based on traits and safety.'), 'c', 'C1'),
            (23, 'Why does Omar argue voluntary ethical pledges by scientists are insufficient?', abc('Too few researchers attend global bioethics summits.', 'Voluntary guidelines cannot stop isolated labs without binding laws.', 'Ethics statements take too long to translate into national languages.'), 'b', 'C1'),
            (24, "What assignment does Professor King set for Wednesday's policy workshop?", abc('Interview patients participating in sickle-cell clinical trials.', 'Calculate the lab costs of screening for off-target DNA mutations.', 'Compare how three nations involve citizen panels in gene-editing oversight.'), 'c', 'B2'),
        ]),
    ]),
    (4, 'Part 4: University Lecture', """Dr. Nair: Welcome back, everyone. Today we're shifting from domestic monetary policy to international trade -- specifically, why global supply chains broke down so dramatically in recent years, and how firms are redesigning them for the coming decade.

To understand why a single delayed cargo ship can leave dealership lots empty across three continents, we first need to examine how global manufacturing operated from the 1990s through 2019. Back then, corporate boards prioritized razor-thin costs above everything else. Rather than paying to store spare parts in huge regional warehouses, companies adopted lean inventory models -- receiving components only hours before assembly. When shipping lanes ran like clockwork, that model generated impressive profits. When shocks arrived, however, there was almost zero cushion left in the system.

Consider the sheer physical scale of how goods actually move. People often assume high-tech products travel mostly by cargo plane. In truth, while air freight carries a notable share of goods by monetary value, roughly eighty percent of total global trade by volume travels across the oceans aboard maritime container vessels.

Because sea trade relies on geography, ships must funnel through narrow corridors -- the Suez Canal, the Panama Canal, the Strait of Malacca. Economists refer to these vulnerable corridors and congested mega-ports as critical chokepoints. When severe drought lowered water levels in Panama or a grounded vessel blocked the Suez Canal, alternative routes around southern Africa added ten to fourteen days of fuel and crew costs overnight.

What surprised many analysts wasn't just port queues, though -- it was extreme component interdependence. You might build ninety-nine percent of a modern car on schedule, yet a shortage of a single tiny component -- namely a specialized semiconductor microchip costing less than five dollars -- can freeze an entire multibillion-dollar assembly line for weeks.

Of course, physical bottlenecks rarely stay contained inside factories. When vital components stall at ports and freight rates quadruple, producers either absorb losses or pass higher costs down to consumers -- triggering rapid price inflation across groceries, electronics, and household appliances.

Even more intriguing is a behavioral distortion supply-chain theorists call the bullwhip effect. Suppose retail shoppers increase their demand for bicycles by just five percent. Fearing shortages, retailers order ten percent more from wholesalers; wholesalers panic and order twenty percent extra from factories; and factories double raw aluminum orders. A tiny ripple at the checkout counter cracks like a whip further up the supply chain, turning mild shortages into chaotic cycles of scarcity followed by bloated gluts.

So, how are global businesses adapting today? The overarching shift is a move away from pure cost efficiency toward operational resilience -- accepting slightly higher buffer costs in exchange for reliable continuity.

Two geographical strategies dominate boardroom discussions right now. First, rather than shipping parts halfway across the Pacific from distant low-wage hubs, many North American and European firms are practicing nearshoring -- relocating assembly plants and key suppliers to neighboring or nearby countries with shorter transit times. Second, instead of buying ninety percent of a material from a single low-cost factory, procurement teams increasingly rely on diversification, splitting contracts across multiple suppliers in distinct regions so a regional storm or factory fire cannot paralyze production.

Technology is playing an equally decisive role inside ports and warehouses. Historically, shippers often lost track of containers once vessels left coastal radar. Today, smart shipping crates equipped with satellite tracking continuously report exact coordinates, internal humidity, and temperature in real time, letting logistics managers reroute perishable cargo before delays turn catastrophic.

Finally, governments and port operators are investing heavily in port automation -- deploying AI-assisted crane scheduling, autonomous yard vehicles, and digital customs clearance to clear unloading bottlenecks during peak shipping seasons. Next lecture, we'll examine the labor and environmental trade-offs of this new supply-chain map. Thanks for your attention!""", [
        ('gap_fill', 'Questions 25-35: Complete the lecture notes below. Write ONE WORD AND/OR A NUMBER for each answer.', [
            (25, 'Before 2019, global firms trimmed warehouse stocks by using _______ inventory models.', None, 'lean', 'B2'),
            (26, 'Approximately _______ percent of global traded goods by volume move by sea.', None, '80', 'B2'),
            (27, 'Narrow canals and congested mega-ports function as critical _______.', None, 'chokepoints', 'B2'),
            (28, 'Missing a single low-cost _______ microchip can halt an entire vehicle factory.', None, 'semiconductor', 'B2'),
            (29, 'Shipping delays and soaring freight rates quickly drive consumer price _______.', None, 'inflation', 'B2'),
            (30, 'Amplified order swings traveling upstream from shoppers illustrate the _______ effect.', None, 'bullwhip', 'C1'),
            (31, 'Companies now balance low costs against operational _______ through larger buffers.', None, 'resilience', 'B2'),
            (32, 'Moving production to neighboring or nearby countries is termed _______.', None, 'nearshoring', 'C1'),
            (33, 'Splitting orders across multiple suppliers in different regions reflects _______.', None, 'diversification', 'C1'),
            (34, 'Containers using _______ tracking transmit location and humidity in real time.', None, 'satellite', 'B2'),
            (35, 'Investing in port _______ speeds up unloading during peak trade seasons.', None, 'automation', 'C1'),
        ]),
    ]),
]


# ======================================================================
# EXTRA WRITING PROMPTS (8 New Authentic DTM Prompts)
# ======================================================================
EXTRA_WRITING_PROMPTS = [
    ('formal_letter', 'Complaint About University Dormitory Conditions', 120, 150, 20, 'You are living in a university dormitory, and several living conditions have recently deteriorated. Write a formal letter to the Dormitory Manager.\n\nIn your letter:\n- describe the specific problems in your room or building (e.g., heating, plumbing, or noise)\n- explain how these issues are affecting your studies and daily life\n- request concrete actions and a clear timeframe for resolving them\n\nWrite 120-150 words. Use an appropriate formal tone and format.'),
    ('formal_letter', 'Application for an Internship at an International Organization', 120, 150, 20, 'You recently saw an advertisement for a summer internship at an international development organization and would like to apply. Write a formal application letter to the Recruitment Coordinator.\n\nIn your letter:\n- state the position you are applying for and where you saw the advertisement\n- outline your academic background, relevant skills, and any previous experience\n- explain why you are interested in this organization and what you hope to contribute\n\nWrite 120-150 words. Use an appropriate formal tone and format.'),
    ('informal_letter', 'Congratulating a Friend on Their Wedding', 120, 150, 20, 'Your close friend recently got married, but you were unable to attend the wedding ceremony due to work or study commitments. Write a letter to your friend.\n\nIn your letter:\n- congratulate them warmly on their marriage and explain why you could not attend\n- ask about how the ceremony and celebration went\n- suggest a time to meet up soon and mention a wedding gift you have for them\n\nWrite 120-150 words. Use a warm, friendly, informal tone.'),
    ('informal_letter', 'Recommending a Book or Movie to a Friend', 120, 150, 20, "Your friend has asked you for recommendations on something interesting to read or watch during their upcoming holiday. Write a letter to your friend recommending a book or movie you recently enjoyed.\n\nIn your letter:\n- tell your friend the title and briefly describe what the book or movie is about\n- explain what you particularly liked about it without spoiling the ending\n- say why you think it would suit your friend's interests\n\nWrite 120-150 words. Use an engaging, informal tone."),
    ('essay', 'Should University Education Be Free for Everyone?', 180, 250, 40, 'Some people believe that university education should be funded entirely by the government so that all citizens can attend free of charge. Others argue that students should pay at least part of their tuition fees.\n\nDiscuss both views and give your own opinion. Support your arguments with clear reasons and relevant examples from your own knowledge or experience.\n\nWrite 180-250 words.'),
    ('essay', 'The Impact of Artificial Intelligence on Employment', 180, 250, 40, 'Rapid advances in artificial intelligence and automation are transforming the modern workplace. While some experts warn that this trend will lead to widespread job losses, others believe it will create new opportunities and boost productivity.\n\nTo what extent do you think artificial intelligence has a positive or negative impact on employment? Support your answer with clear reasons and relevant examples.\n\nWrite 180-250 words.'),
    ('essay', 'Benefits and Drawbacks of Studying Abroad', 180, 250, 40, 'An increasing number of students are choosing to pursue higher education in a foreign country rather than studying in their home country.\n\nWhat are the main advantages and disadvantages of studying abroad? Do the benefits outweigh the drawbacks? Support your views with logical arguments and relevant examples.\n\nWrite 180-250 words.'),
    ('essay', 'Should Governments Ban Single-Use Plastics?', 180, 250, 40, 'Plastic pollution has become one of the most pressing environmental challenges worldwide. Some people argue that governments should immediately ban all single-use plastic products, while others believe that gradual regulation and recycling initiatives are more practical.\n\nDo you agree or disagree that single-use plastics should be banned? Give reasons for your answer and include relevant examples.\n\nWrite 180-250 words.'),
]


# ======================================================================
# EXTRA SPEAKING PROMPTS & C1 MODEL ANSWERS (Prompts 13 to 20)
# ======================================================================
EXTRA_SPEAKING_PROMPTS = [
    (1, 'Food and Cooking', 15, 45, "Answer the following questions about food and cooking:\n1. Do you prefer home-cooked meals or eating out at restaurants? Why?\n2. Is there a traditional dish from your country that you enjoy preparing or eating?\n3. How have people's eating habits changed in recent years?"),
    (1, 'Travel and Tourism', 15, 45, 'Answer the following questions about travel and tourism:\n1. What kind of destinations do you prefer to visit when you travel?\n2. Do you think traveling is better for relaxation or for learning about new cultures?\n3. How has tourism changed the places people visit most often?'),
    (2, 'Describe a Teacher Who Influenced You', 45, 90, 'Describe a teacher who had a significant positive influence on you.\n\nYou should say:\n- who this teacher was and what subject they taught\n- what made their teaching methods or personality memorable\n- how they supported or inspired you personally\nand explain why their influence has stayed with you over the years.'),
    (2, 'Describe a Festival or Celebration', 45, 90, 'Describe an important festival or celebration in your country or culture.\n\nYou should say:\n- what the celebration is called and when it takes place\n- what traditions, foods, or activities are associated with it\n- how you and your family typically celebrate it\nand explain why this festival remains meaningful in modern society.'),
    (2, 'Describe a Time You Helped Someone', 45, 90, 'Describe a memorable occasion when you helped someone in need.\n\nYou should say:\n- who the person was and what situation they were facing\n- what actions you took to assist them\n- how the situation turned out in the end\nand explain how this experience affected you.'),
    (3, 'Climate Change and Individual Responsibility', 30, 90, 'Discuss the following questions about climate change and responsibility:\n1. How much impact can individual lifestyle changes really have on combating climate change?\n2. Should governments and corporations bear primary responsibility, or must citizens also change their habits?\n3. What practical measures are most effective in encouraging environmentally responsible behavior?'),
    (3, 'Technology in Education', 30, 90, 'Discuss the following questions about technology in education:\n1. In what ways has digital technology improved learning opportunities for students?\n2. What are the main risks of relying too heavily on screens and AI tools in classrooms?\n3. How should schools balance traditional teaching methods with modern educational technology?'),
    (3, 'Urbanization and Quality of Life', 30, 90, 'Discuss the following questions about urbanization and quality of life:\n1. Why do so many people continue to migrate from rural areas to major cities?\n2. What challenges does rapid urban growth create for housing, transport, and the environment?\n3. How can urban planners design cities that remain livable as populations grow?'),
]

EXTRA_SPEAKING_C1_MODELS = {
    13: {
        "text": "Without a doubt, I have a strong preference for home-cooked meals, primarily because preparing food from scratch gives me complete control over both nutritional quality and flavor. While dining out can be an enjoyable social occasion, restaurant dishes are often overly rich, whereas cooking at home allows me to strike a healthier balance. One traditional dish I genuinely take pride in making is Uzbek plov. Although mastering the exact ratio of spices, carrots, and rice requires considerable patience, the aroma that fills the kitchen makes every effort worthwhile. What fascinates me most is how culinary traditions serve as a living link to our heritage, bringing extended families together around a single table. In recent years, however, I have noticed a marked shift in people's eating habits, largely driven by hectic urban lifestyles. Far too many busy professionals now rely on convenience foods and delivery apps, which has gradually eroded the custom of unhurried family dinners. Nevertheless, there is a growing counter-movement among younger generations who are rediscovering wholesome, locally sourced ingredients.",
        "collocations": [
            {"phrase": 'from scratch', "uz": 'noldan boshlab tayyorlamoq'},
            {"phrase": 'strike a healthier balance', "uz": "sog'lomroq muvozanatni saqlamoq"},
            {"phrase": 'culinary traditions', "uz": "pazandachilik an'analari"},
            {"phrase": 'hectic urban lifestyles', "uz": 'shoshqaloq shahar turmush tarzi'},
        ],
        "structure": "Concessive clauses ('While dining out...', 'Although mastering...'), contrastive subordination ('whereas cooking at home...'), a what-cleft sentence for emphasis ('What fascinates me most is...'), participle clauses ('bringing extended families...', 'largely driven by...'), and present perfect for ongoing societal trends ('have noticed', 'has gradually eroded')."
    },
    14: {
        "text": "Whenever I plan a trip, I tend to gravitate toward historic cities and lesser-known rural towns rather than crowded beach resorts. Venturing off the beaten track invariably rewards travelers with authentic encounters that glossy tourist brochures rarely capture. For me, travel is fundamentally an educational pursuit rather than mere escapism. While lying by a pool certainly helps recharge one's batteries, immersing yourself in unfamiliar customs, sampling regional cuisine, and conversing with local residents genuinely broadens your horizons. Had I not visited ancient Silk Road cities like Samarkand and Bukhara as a student, I would never have appreciated the depth of Central Asian architectural history in quite the same way. On the downside, mass tourism has dramatically reshaped many popular destinations in recent decades. Rising visitor numbers have boosted local economies, yet unchecked commercialization has simultaneously driven up living costs and strained fragile ecosystems. Consequently, I strongly believe that sustainable travel practices, such as supporting family-run guesthouses and traveling during the off-peak season, are essential if we wish to preserve cultural authenticity for future generations.",
        "collocations": [
            {"phrase": 'off the beaten track', "uz": 'sayyohlar kam boradigan joy'},
            {"phrase": 'broadens your horizons', "uz": 'dunyoqarashingizni kengaytiradi'},
            {"phrase": 'mass tourism', "uz": 'ommaviy turizm'},
            {"phrase": 'unchecked commercialization', "uz": 'nazoratsiz tijoratlashuv'},
        ],
        "structure": "Inverted third conditional ('Had I not visited..., I would never have appreciated...'), gerund phrases as subjects ('Venturing off...', 'immersing yourself...'), concessive subordination ('While lying...'), present perfect for cumulative impact ('has dramatically reshaped', 'have boosted'), and a first conditional with 'if' ('if we wish to preserve...')."
    },
    15: {
        "text": 'One educator who left an indelible mark on my academic journey was Mr. Karimov, my high school literature and rhetoric teacher. Unlike instructors who relied solely on rote memorization, he transformed every lesson into a lively intellectual debate, encouraging us to question assumptions and articulate reasoned arguments. What set him apart was his remarkable ability to spot untapped potential in quiet students. At the time, I was painfully reluctant to speak in front of an audience, yet he gently pushed me to enter a regional debate tournament. Not only did he stay after classes to help me refine my persuasive techniques, but he also taught me that constructive criticism is a stepping stone rather than a setback. Under his mentorship, my self-confidence grew exponentially, and I discovered a genuine passion for analytical writing. Even though several years have passed since I graduated, his voice still resonates whenever I prepare a presentation or tackle a complex problem. Ultimately, he instilled in me an enduring intellectual curiosity that no textbook alone could ever have imparted.',
        "collocations": [
            {"phrase": 'indelible mark', "uz": "o'chmas iz"},
            {"phrase": 'rote memorization', "uz": 'quruq yodlash'},
            {"phrase": 'untapped potential', "uz": 'ochilmagan salohiyat'},
            {"phrase": 'constructive criticism', "uz": 'konstruktiv (foydali) tanqid'},
        ],
        "structure": "Negative inversion ('Not only did he stay..., but he also taught...'), a what-cleft sentence ('What set him apart was...'), participle phrase ('encouraging us...'), concessive clause ('Even though several years have passed...'), and a past modal of hypothetical deduction ('could ever have imparted')."
    },
    16: {
        "text": 'The celebration I hold dearest is Navruz, the traditional spring equinox festival observed across Uzbekistan and much of Central Asia on March twenty-first. Marking the renewal of nature and the arrival of a new agricultural year, Navruz carries an uplifting atmosphere of optimism and reconciliation. Weeks before the holiday, neighborhoods come alive with communal clean-up campaigns known as hashar, and elders begin preparing sumalak, a rich, sweet pudding slow-cooked overnight from sprouted wheat. In my family, the morning begins with visiting older relatives to offer warm wishes, followed by an abundant feast shared with neighbors regardless of background. It is this spirit of generosity that fosters such a profound sense of community in an increasingly individualistic world. What makes Navruz truly timeless is its ability to bridge generational divides: young children fly kites in open courtyards while grandparents pass down folk songs and timeless proverbs. In an era dominated by fast-paced digital routines, pausing once a year to celebrate heritage, gratitude, and social harmony reminds us of the enduring values that bind society together.',
        "collocations": [
            {"phrase": 'spring equinox', "uz": 'bahorgi tengkunlik'},
            {"phrase": 'sense of community', "uz": "jamoaviylik tuyg'usi"},
            {"phrase": 'bridge generational divides', "uz": "avlodlar o'rtasidagi tafovutni yo'qotmoq"},
            {"phrase": 'social harmony', "uz": 'ijtimoiy totuvlik'},
        ],
        "structure": "Reduced relative and participle clauses ('observed across...', 'Marking the renewal...', 'known as...', 'followed by...', 'dominated by...'), an it-cleft sentence ('It is this spirit of generosity that...'), a what-cleft sentence ('What makes Navruz truly timeless is...'), and a gerund subject ('pausing once a year... reminds us')."
    },
    17: {
        "text": 'A few winters ago, I had an experience that taught me the true value of empathy when an elderly neighbor, Mrs. Akhmedova, slipped on an icy pavement outside our apartment building. Having noticed her struggling to stand while clutching heavy grocery bags, I immediately rushed over to ensure she had not sustained a serious injury. Although she insisted she was fine, her ankle was visibly swollen, so I carried her shopping upstairs and contacted her daughter, who lived across town. While waiting for her family to arrive, I brewed hot tea, fetched an ice pack to ease the discomfort, and kept her company so that she would not feel anxious. By the time her daughter walked through the door, the initial shock had subsided, and they later informed me that it was only a minor sprain. Looking back, it was a modest gesture on my part, yet the heartfelt gratitude she expressed stayed with me long afterward. That single afternoon reinforced my conviction that small acts of kindness can forge lasting trust between neighbors and make urban communities far more humane.',
        "collocations": [
            {"phrase": 'sustained a serious injury', "uz": 'jiddiy jarohat olmoq'},
            {"phrase": 'ease the discomfort', "uz": 'noqulaylikni yengillashtirmoq'},
            {"phrase": 'heartfelt gratitude', "uz": 'samimiy minnatdorlik'},
            {"phrase": 'forge lasting trust', "uz": "mustahkam ishonch o'rnatmoq"},
        ],
        "structure": "Perfect participle clause ('Having noticed her struggling...'), concessive clause ('Although she insisted...'), past perfect for earlier events ('had not sustained', 'had subsided'), a time clause with 'By the time', a non-defining relative clause ('who lived across town'), and an appositive noun clause ('my conviction that...')."
    },
    18: {
        "text": 'When assessing responsibility for climate change, it would be overly simplistic to place the burden exclusively on either ordinary citizens or powerful institutions. Admittedly, individual actions, such as curbing single-use plastics, conserving electricity, and opting for public transit, may appear negligible when weighed against industrial emissions. Yet collective behavioral shifts can send powerful market signals that compel corporations to adopt cleaner production methods. That said, structural change remains indispensable, because consumers cannot realistically make sustainable choices if affordable green infrastructure does not exist. Were governments to invest heavily in renewable energy grids and impose stricter carbon pricing on heavy polluters, the overall reduction in greenhouse gases would be far more substantial. Consequently, the most effective strategy lies in a dual approach that pairs legislative accountability with public education. When eco-friendly alternatives are subsidized and made convenient, for instance through reliable electric buses or deposit-return recycling schemes, citizens naturally gravitate toward lower-impact habits. Ultimately, mitigating global warming requires synchronized action in which personal stewardship reinforces decisive policy reform rather than serving as a substitute for it.',
        "collocations": [
            {"phrase": 'collective behavioral shifts', "uz": "jamoaviy xulq-atvor o'zgarishlari"},
            {"phrase": 'renewable energy grids', "uz": 'qayta tiklanuvchi energiya tarmoqlari'},
            {"phrase": 'legislative accountability', "uz": 'qonunchilik asosidagi javobgarlik'},
            {"phrase": 'mitigating global warming', "uz": 'global isishni yumshatish'},
        ],
        "structure": "Inverted second conditional ('Were governments to invest..., the overall reduction... would be...'), reduced temporal clauses ('When assessing...', 'when weighed against...'), passive constructions ('are subsidized and made convenient'), prepositional relative clause ('in which personal stewardship...'), and balanced discourse markers ('Admittedly', 'That said', 'Consequently')."
    },
    19: {
        "text": "Digital technology has undeniably democratized access to education, allowing learners in remote regions to explore interactive simulations, virtual laboratories, and world-class university lectures at minimal cost. Adaptive software can also tailor exercises to an individual student's pace, providing instant diagnostic feedback that traditional paper worksheets simply cannot match. Nevertheless, an uncritical reliance on screens and generative AI tools poses significant pedagogical risks. Chief among these is the temptation to outsource critical thinking, whereby students submit polished, algorithmically generated essays without genuinely grappling with underlying concepts. Furthermore, prolonged screen exposure has been linked to fragmented attention spans and diminished face-to-face collaboration. To strike the right balance, educational institutions ought to treat technology as an instructional catalyst rather than a replacement for human mentorship. While digital platforms can streamline administrative tasks and enrich visual explanations, classroom discussions, hands-on experiments, and Socratic questioning remain irreplaceable for nurturing analytical depth. Only by combining thoughtful technological integration with strong foundational pedagogy, and actively working to bridge the digital divide, can schools prepare young people for an increasingly complex workforce.",
        "collocations": [
            {"phrase": 'democratized access', "uz": 'teng kirish imkoniyatini yaratmoq'},
            {"phrase": 'fragmented attention spans', "uz": 'diqqatning tarqoqlashuvi'},
            {"phrase": 'instructional catalyst', "uz": "o'quv jarayonini tezlashtiruvchi omil"},
            {"phrase": 'bridge the digital divide', "uz": 'raqamli tafovutni bartaraf etmoq'},
        ],
        "structure": "Negative inversion with 'Only by' ('Only by combining... can schools prepare...'), formal relative clause with 'whereby' ('whereby students submit...'), present perfect passive ('has been linked to...'), participle phrases ('allowing learners...', 'providing instant...'), and concessive subordination ('While digital platforms can streamline...')."
    },
    20: {
        "text": 'Rapid urbanization continues largely because metropolitan hubs act as powerful magnets for higher education, specialized healthcare, and upward social mobility. For ambitious young adults in rural provinces, relocating to a major city often represents the clearest pathway to diverse career prospects that simply do not exist locally. However, when urban populations expand faster than municipal planning can accommodate, the resulting strain on quality of life becomes acute. Unregulated construction frequently triggers severe traffic congestion, skyrocketing housing prices, and a steady loss of green spaces, leaving low-income residents pushed toward poorly connected outskirts. Air pollution and noise levels further erode public well-being. Fortunately, forward-thinking urban design can reconcile population density with livability. Rather than allowing cities to sprawl endlessly outward, planners should prioritize mixed-use neighborhoods where workplaces, schools, and clinics are accessible within a short walk or bike ride. Expanding reliable metro networks, enforcing strict emissions standards, and preserving urban parks not only curb environmental degradation but also foster healthier, more cohesive communities. Ultimately, a thriving city is defined less by the height of its skyscrapers than by how equitably it serves all its inhabitants.',
        "collocations": [
            {"phrase": 'upward social mobility', "uz": "ijtimoiy pog'onadan ko'tarilish"},
            {"phrase": 'skyrocketing housing prices', "uz": 'keskin oshib borayotgan uy-joy narxlari'},
            {"phrase": 'environmental degradation', "uz": 'atrof-muhitning yemirilishi'},
            {"phrase": 'cohesive communities', "uz": 'hamjihat jamoalar'},
        ],
        "structure": "Correlative conjunction ('not only curb... but also foster...'), comparative negation ('defined less by... than by...'), gerund phrases as subjects ('relocating to...', 'Expanding reliable metro networks...'), participle clause of result ('leaving low-income residents pushed...'), and relative clauses ('that simply do not exist', 'where workplaces... are accessible')."
    },
}
