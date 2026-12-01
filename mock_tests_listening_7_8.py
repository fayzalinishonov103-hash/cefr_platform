"""CEFR Multilevel Listening Mock Tests 7 and 8 (35 questions each, Parts 1-4)."""


def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]


TFNG = [["true", "True"], ["false", "False"], ["ng", "Not Given"]]


# ==============================================================================
# LISTENING MOCK TEST 7 AUDIO SCRIPTS
# ==============================================================================

L7_P1_AUDIO_SCRIPT = """Narrator: CEFR Multilevel Listening Mock Test 7. Part 1. You will hear four short conversations. Answer questions 1 to 8.

Conversation 1:
Woman: Good evening, welcome to the Harborview Hotel. Checking in?
Man: Yes, please. The name is Daniel Mercer. I booked a standard double room for three nights.
Woman: Let me pull up your reservation... ah, yes, Mr. Mercer, three nights checking out Friday. Actually, because our fourth floor is undergoing quiet repainting, we've upgraded you at no extra charge to a corner room overlooking the marina on the sixth floor.
Man: Oh, that's wonderful, thank you! What time does breakfast start tomorrow? I have an early conference session.
Woman: Our hot buffet opens at six-thirty in the ground-floor dining room and runs until ten. Here's your keycard—your room is six-twelve, and the elevators are just past the coffee lounge.

Conversation 2:
Man: Hi there, I'm a new postgraduate student in the chemistry department and I need to activate my university library card.
Woman: Welcome! Let me check your student ID... okay, your account is active now. That lets you borrow up to fifteen books at a time for a standard four-week loan.
Man: Fifteen books, great. Are the quiet study pods on the third floor open twenty-four hours?
Woman: During exam weeks they are, yes, though normally the main library closes at eleven p.m. on weekdays and eight on weekends. Also, remember that laptops and tablets are fine on all floors, but hot food isn't permitted anywhere past the entrance turnstiles—only lidded water bottles.
Man: Got it—no hot food inside. Thanks for the help!

Conversation 3:
Woman: Excuse me, I'm waiting for the 2:15 express train to Bristol, and the departure board just switched to "Delayed." Do you know how long it will be?
Man: Let me check the live dispatch feed... yes, there was a signaling fault just outside Reading, so the 2:15 service is running approximately twenty-five minutes behind schedule. It's currently expected at 2:40 from Platform Four.
Woman: Platform Four? Wait—my ticket says Platform Two.
Man: That was the original platform, yes, but we moved it to Platform Four to let the slower commuter train clear first. If you're in a hurry, there's a stopping service leaving in five minutes from Platform One, though it still arrives in Bristol ten minutes later than the delayed express.
Woman: I'll stick with the express on Platform Four, then. Thank you!

Conversation 4:
Man: Good morning, Clayworks Studio. How can I help you?
Woman: Hi, I'd like to book two places on your Saturday beginner pottery workshop—the wheel-throwing class.
Man: Let's see... this Saturday, the morning session at ten o'clock is completely full, I'm afraid. However, we still have three spots left in the afternoon workshop starting at two-thirty.
Woman: Two-thirty works fine for both of us. How much is it, and do we need to bring aprons?
Man: It's forty-two pounds per person, which includes all clay, glaze, kiln firing, and aprons. Just wear short sleeves and trim long fingernails if possible—and note that your finished bowls will be ready for pickup in two weeks after firing.
Woman: Perfect! Put us down for two spots at two-thirty."""

L7_P2_AUDIO_SCRIPT = """Narrator: Part 2. You will hear a park ranger briefing new conservation volunteers at Pinecrest National Park. Answer questions 9 to 16.

Ranger: Good morning, everyone, and welcome to Pinecrest National Park. I'm Marcus Reed, senior trail ranger here at the North Ridge station. Before we hand out tools and split into crews, I want to give you an overview of the park and walk through today's conservation priorities.

Visitors often think Pinecrest was logged heavily right up until the 1990s. In fact, commercial timber harvesting ended here back in 1968, when the state purchased the valley to protect the watershed that supplies drinking water to three neighboring towns. Today, the reserve covers forty-eight square kilometers of old-growth cedar forest, subalpine meadows, and glacial streams.

Normally, our Saturday volunteer teams begin by clearing fallen branches along the Riverside Loop. However, heavy spring snowmelt washed out a wooden footbridge near Mile Marker Three earlier this week, so the Riverside Loop is closed to everyone—including volunteers—until our structural engineers finish replacing the supports next Thursday. Instead, all teams will work on the upper ridge today.

Crew A will hike up to the Whispering Pines overlook. Your main task is pulling out invasive Scotch broom shrubs that crowd out native lupine wildflowers, and stacking the cut brush at the trailhead for chipping. Please pay close attention to one rule: do not dig out shrubs within two meters of the creek bank. Disturbance there loosens sandy soil and washes silt straight into trout spawning gravel.

Crew B will join our trail maintenance specialists along the Cedar Crest switchbacks. You'll be cleaning out drainage ditches—we call them water bars—so summer thunderstorms don't carve deep gullies down the footpath.

Now for safety and logistics. Please wear your high-visibility vests at all times on the ridge, because mountain bikers share the lower connector path on Saturdays. Keep at least two liters of water in your pack; there are no refill taps above the visitor center. At twelve-thirty, everyone will meet back at the Timberline Shelter, where the park provides hot soup, rolls, and tea—though please bring your own reusable mug if you have one, as we've phased out disposable cups.

Before we wrap up, two quick updates. First, our wildlife biologists asked me to remind you not to approach or feed any marmots near the rocky outcrops. Second, next month the park is launching a citizen-science mobile app so hikers and volunteers can log wildflower bloom dates across the reserve. Thanks again for giving your Saturday to Pinecrest—let's grab gloves and head out!"""

L7_P3_AUDIO_SCRIPT = """Narrator: Part 3. You will hear an engineering professor, Dr. Patel, discussing community solar microgrids and battery storage with two graduate students, Liam and Maya. Answer questions 17 to 24.

Dr. Patel: Come in, Liam and Maya. I've read your draft case study on rural solar microgrids and battery storage. Before you present at Thursday's energy symposium, let's examine a few key points. Maya, why did the Oakridge village microgrid perform better than expected during January's ice storm?

Maya: Well, most people assume solar panels are useless in winter, but Oakridge stayed powered for seventy-two hours after the main utility line snapped. The real hero wasn't the rooftop panels—they were covered in snow for half the storm. It was the pre-storm battery dispatch protocol. Weather forecasts triggered automated charging from the main grid twenty-four hours before the ice hit, bringing the lithium-iron-phosphate bank to ninety-five percent capacity.

Dr. Patel: Good distinction. Liam, you compared lithium-ion batteries with vanadium flow batteries for community scale. What was your main conclusion?

Liam: At first I expected vanadium flow batteries to win outright because they don't degrade over twenty years and aren't a fire hazard. But once we modeled a village of three hundred homes, the upfront capital cost and the sheer physical footprint of the electrolyte tanks made flow batteries impractical for small towns. Lithium-iron-phosphate won on cost per kilowatt-hour for four-to-six-hour daily cycling, though flow batteries still make sense for industrial sites needing twelve-hour backup.

Dr. Patel: Right—storage duration changes the economics completely. Maya, what about the voltage-fluctuation problem you noted when too many houses exported rooftop solar at midday?

Maya: That surprised us. Even though the community battery absorbed most of the surplus, three streets at the far end of the feeder line experienced over-voltage trips around noon. Standard inverters simply shut down to protect appliances, which ironically wasted clean energy. Upgrading those specific smart inverters to absorb reactive power solved the trips without replacing any overhead cables.

Dr. Patel: Neat engineering fix. Now, let's talk about the governance section of your paper. Did the residents manage billing smoothly?

Liam: Mostly, yes, though there was tension early on. Households that installed large rooftop arrays felt they were subsidizing neighbors who only drew power at night without contributing panels. Switching from a flat monthly membership fee to a time-of-use tariff—where midday solar exports earn credits and evening peak draw costs more—settled the dispute fairly quickly.

Dr. Patel: And what flaw did I flag in your financial payback table?

Maya: Ah, you pointed out that we assumed battery replacement in year ten would cost the same per kilowatt-hour as today, ignoring projected manufacturing declines—and we also forgot to subtract the annual insurance premium for the battery enclosure!

Dr. Patel: Exactly. Fix both of those numbers, and also trim your overly long history of early twentieth-century rural electrification so you have time for the live inverter simulation at the end.

Liam: Will do—we'll update the payback model tonight and cut the historical slides down to two minutes."""

L7_P4_AUDIO_SCRIPT = """Narrator: Part 4. You will hear part of an economics lecture on cognitive biases in everyday financial decision-making. Answer questions 25 to 35.

Lecturer: Good morning, everyone. Today we're stepping away from classical "rational actor" models to explore behavioral economics—specifically, how predictable cognitive biases shape the way ordinary people spend, save, and invest.

Classical economic theory long assumed that individuals weigh every financial choice calmly, calculating expected utility like a pocket calculator. In reality, our brains rely on mental shortcuts—called heuristics—that evolved for quick survival rather than modern spreadsheets. In the 1970s, psychologists Daniel Kahneman and Amos Tversky revolutionized the field by documenting these systematic errors in judgment.

One of the most powerful forces they uncovered is loss aversion. Experiments consistently show that the psychological pain of losing one hundred dollars feels roughly twice as intense as the pleasure of gaining the exact same amount. Because losses hurt so much more than equivalent gains feel good, investors often hold onto falling stocks far too long, hoping to break even rather than admit a loss.

Closely related is the sunk cost fallacy. Imagine buying a non-refundable concert ticket for eighty dollars, only to come down with a miserable flu on the evening of the show. A rational decision-maker ignores the eighty dollars—it's already gone—and stays home in bed. Yet many people drag themselves out in the rain simply because they don't want to feel they "wasted" the money. Firms fall into this trap too, pouring extra millions into failing software projects just to justify earlier spending.

Another pervasive distortion is anchoring bias. When people estimate an uncertain price—say, the value of a used car or a house—they latch onto the very first number they hear, even if that number is arbitrary. Retailers exploit this constantly: placing a three-hundred-dollar jacket next to a seventy-dollar shirt makes the shirt seem like a bargain, regardless of its actual quality.

Then there is present bias, sometimes called hyperbolic discounting. Humans heavily overvalue immediate rewards compared to future benefits. Offered fifty dollars today or sixty dollars in one month, many people grab the fifty today—even though waiting thirty days yields an enormous annualized return. This impatience explains why voluntary retirement savings often lag unless employers set up automatic enrollment.

Speaking of defaults, behavioral economists Richard Thaler and Cass Sunstein popularized the concept of a "nudge"—designing choices so the sensible option is the easiest one without banning alternatives. When companies switch retirement plans from opt-in to automatic opt-out, participation rates routinely jump from around forty percent to nearly ninety percent.

Finally, beware of confirmation bias in financial news. Once an investor buys shares in a company, they naturally seek out upbeat articles praising its management while dismissing warning signs in quarterly reports. To counter these blind spots, behavioral researchers recommend simple pre-commitment rules: automated monthly transfers, cooling-off periods before major purchases, and checklists before any trade. Next week, we'll examine how these same biases influence public health policy."""


# ==============================================================================
# LISTENING MOCK TEST 8 AUDIO SCRIPTS
# ==============================================================================

L8_P1_AUDIO_SCRIPT = """Narrator: CEFR Multilevel Listening Mock Test 8. Part 1. You will hear four short conversations. Answer questions 1 to 8.

Conversation 1:
Woman: Oakwood Dental Care, good morning. How can I help?
Man: Hi, this is Kevin Brooks. I need to book a routine checkup and cleaning—preferably sometime next week.
Woman: Let's see... Dr. Evans has an opening on Tuesday afternoon at three-fifteen, or Thursday morning at nine-forty. Which suits you better?
Man: Thursday at nine-forty is ideal; I can head straight to the office afterward. Oh, and I changed jobs recently—do I need to bring my new dental insurance card?
Woman: Yes, please bring the physical card or a clear photo on your phone, and try to arrive ten minutes early so we can update your contact details at reception. The checkup itself takes about thirty minutes.
Man: Ten minutes early on Thursday—got it. Thanks!

Conversation 2:
Man: Good afternoon, Bellweather Rare Books. How may I assist you?
Woman: Hello, I'm calling to check on a special order I placed two weeks ago—a first-edition botanical atlas under the name Clara Singh.
Man: Let me check our acquisition log, Ms. Singh... ah, yes! The dealer in Edinburgh shipped it yesterday, so it's due to arrive at our shop tomorrow afternoon. We'll inspect the binding first, then hold it for you.
Woman: That's great news. Can I pay the remaining balance when I pick it up on Saturday?
Man: Of course—your twenty-five-pound deposit is already credited, leaving ninety-five pounds due at collection. Just remember we're closed on Sundays, and on Saturdays we shut at four p.m. instead of six.
Woman: I'll be there Saturday around noon. Thank you!

Conversation 3:
Woman: Good afternoon, SkyLine Airlines check-in. Where are you flying today?
Man: Hi, I'm on the 5:20 flight to Toronto. I'm currently in Economy, but it's a long flight—do you happen to have any seats left in Premium Economy?
Woman: Let me check the cabin map... yes, we have two aisle seats remaining in Premium Economy, both in Row Fourteen. The paid upgrade fee at the counter today is one hundred and forty pounds.
Man: One hundred and forty pounds? Hmm, does that include an extra checked suitcase?
Woman: It includes priority boarding, extra legroom, and a hot two-course meal, though checked baggage allowance stays at one twenty-three-kilogram bag. If you'd like to use frequent-flyer miles instead, it's twelve thousand miles.
Man: I'll use the twelve thousand miles—please go ahead and move me to Row Fourteen!

Conversation 4:
Man: Welcome to the City History Museum! Would you like an audio guide to go with your entry ticket?
Woman: Yes, please—is there an extra charge for it?
Man: Not at all, audio guides are included free with general admission. We have commentary in six languages, and there's also a shorter forty-five-minute highlights tour if you don't have time for the full two-hour route.
Woman: Forty-five minutes sounds perfect since I have a train to catch. Where do I start?
Man: Head straight up the marble staircase to Gallery One—the Roman Foundations room—and press "Play" when you see the green number one plaque beside the mosaic floor. When you're finished, simply drop the handset into the blue return bin by the gift shop exit."""

L8_P2_AUDIO_SCRIPT = """Narrator: Part 2. You will hear a university careers advisor orienting students at the start of the Annual Career Fair. Answer questions 9 to 16.

Advisor: Good morning, everyone, and welcome to the Northbridge University Annual Career Fair! I'm Sandra Kim, lead advisor at the Student Employment Center, and before the exhibition doors open at ten o'clock, I want to walk you through how the hall is organized and share a few tips to make your morning count.

First, a little context. This fair started back in 2004 with just eighteen local accounting and engineering firms squeezed into the old student union basement. Today, we're hosting ninety-four employers across the entire Main Sports Pavilion, from global software companies and hospital networks to environmental nonprofits and public-policy fellowships.

To help you navigate without feeling overwhelmed, we've color-coded the floor into three zones. Zone Blue, on the left side of the court, features technology, data science, and engineering recruiters. Zone Green, down the center, houses healthcare, life sciences, and sustainability organizations. Zone Gold, along the right wall, covers finance, media, education, and government agencies.

Here is one very important rule about the quiet interview booths behind Zone Gold: please do not walk into those curtained booths unless a recruiter has specifically invited you for a scheduled fifteen-minute screening chat. Those spaces are reserved for pre-booked interviews, and wandering in disrupts candidates mid-conversation.

Now, how should you approach a busy booth? Don't just drop off a paper resume and walk away—in fact, over eighty percent of employers here no longer collect paper CVs at all. Instead, scan the QR code on each table's badge to upload your profile directly to their portal. Still, keep two or three printed copies in your folder in case a smaller local charity asks for one.

Also, take advantage of our free LinkedIn headshot studio set up on the upstairs balcony between ten-thirty and three-thirty. Wait times are usually shortest right around twelve-fifteen when most students head out for lunch. Speaking of food, please keep all coffee cups and snacks outside the main pavilion floor—only bottled water is allowed inside to protect the wooden basketball court surface.

Finally, two quick announcements. First, every employer marked with a silver star on your printed map is actively sponsoring international student work visas this year. Second, at two p.m. in Seminar Room B, a panel of recent alumni will run a live workshop on negotiating your first graduate salary. Good luck out there—doors open in five minutes!"""

L8_P3_AUDIO_SCRIPT = """Narrator: Part 3. You will hear an ecology professor, Dr. Harrison, discussing trophic rewilding and apex predators with two undergraduate students, Chloe and Omar. Answer questions 17 to 24.

Dr. Harrison: Morning, Chloe and Omar. Let's review your literature review on trophic rewilding—specifically, reintroducing apex predators to restore degraded ecosystems. Chloe, you focused heavily on the famous wolf reintroduction in Yellowstone National Park. What nuance did you find in recent studies?

Chloe: Well, the popular textbook story says wolves single-handedly transformed Yellowstone's rivers by scaring elk away from willow thickets along the banks—a neat "trophic cascade." Newer hydrological research shows that story was oversimplified. Wolves certainly reduced elk browsing in some valleys, but riverbanks only recovered fully where beavers also returned to build dams and raise the water table, and where multi-year droughts ended.

Dr. Harrison: Good—ecosystem recovery rarely has just one driver. Omar, you looked at predator reintroductions in European farmland landscapes. What's the biggest practical obstacle there?

Omar: Unlike vast North American parks, Western Europe is a patchwork of small farms, highways, and villages. When lynx or wolves return, livestock losses—especially sheep—spark immediate political backlash. Even when governments compensate farmers financially after an attack, the paperwork takes months and doesn't cover the stress or lost breeding stock. Preventive measures like electric fencing and livestock guardian dogs work much better than after-the-fact payouts.

Dr. Harrison: Very true. Chloe, what about the argument that large predators can replace human hunting entirely?

Chloe: Ecologists are cautious about that. Predators like wolves mostly target sick, very young, or elderly deer, which improves herd health, whereas human hunters often select prime adults. However, in densely populated regions where apex predators simply can't establish large enough territories, regulated culling remains necessary to stop deer from stripping forest undergrowth.

Dr. Harrison: Let's check your methodology section. Omar, I noticed a gap in how you compared predator density across your six European case studies.

Omar: Right—you flagged that three of the studies measured wolf density per hundred square kilometers using winter snow-track counts, while the other three relied on summer camera-trap grids, which aren't directly comparable without a calibration factor!

Dr. Harrison: Exactly. Note that limitation explicitly in your discussion. Also, you both spent four pages summarizing nineteenth-century predator eradication laws. Trim that historical background down so you have space to evaluate how GPS collars are helping shepherds receive early warnings when collared wolves approach pastures.

Chloe: Makes total sense—we'll cut the nineteenth-century history to two paragraphs, add the survey-method caveat, and expand the section on GPS alert technology."""

L8_P4_AUDIO_SCRIPT = """Narrator: Part 4. You will hear part of a computer science lecture on the history and evolution of cryptography. Answer questions 25 to 35.

Lecturer: Welcome, everyone, to today's lecture on the history and evolution of cryptography—the science of protecting information through codes and ciphers.

For over two thousand years, secret communication relied on what we call symmetric encryption, where both the sender and the receiver share the exact same secret key. One of the earliest documented examples is the Caesar cipher, used by Julius Caesar to send military dispatches. It works by shifting every letter of the alphabet forward by a fixed number of places—say, three letters. Simple as it sounds, a shift cipher is trivially broken by checking all twenty-five possible shifts.

By the ninth century, Arab mathematician Al-Kindi discovered an even more powerful attack: frequency analysis. Because letters like "E" and "T" appear far more often in English than "Z" or "Q," analysts can crack any simple substitution cipher just by counting letter frequencies in the scrambled text.

To defeat frequency analysis, Renaissance cryptographers invented polyalphabetic ciphers, which cycle through multiple substitution alphabets using a repeating keyword. For three centuries, the Vigenere cipher was nicknamed "the indecipherable cipher," until nineteenth-century mathematicians realized that once you guess the keyword length, the message splits back into simple shift ciphers.

Cryptography entered the mechanical age during World War Two with Germany's Enigma machine. Using rotating wired wheels—called rotors—and a plugboard, Enigma scrambled each keypress into a different letter that changed with every single stroke. Yet human habits and brilliant mathematics at Bletchley Park, led by Alan Turing and his team, exploited predictable weather-report openings and built electromechanical machines called Bombes to test rotor settings at high speed.

The modern digital era faced a fundamental dilemma: how can two strangers—say, a shopper and an online bank—agree on a secret key over a public internet cable without an eavesdropper copying it? In 1976, Whitfield Diffie and Martin Hellman solved this key-exchange puzzle, paving the way for asymmetric, or public-key, cryptography.

In a public-key system like RSA, invented in 1977, every user has a pair of mathematically linked keys: a public key shared openly with the world to lock messages, and a private key kept strictly secret to unlock them. The security of RSA rests on a clever asymmetry: multiplying two huge prime numbers takes a computer microseconds, whereas factoring their giant product back into primes takes conventional computers thousands of years.

Today, secure web traffic—marked by HTTPS in your browser—combines both worlds: it uses public-key cryptography briefly at the start to agree on a shared session key, then switches to fast symmetric algorithms like AES to encrypt the actual data stream. Looking ahead, however, future quantum computers running Shor's algorithm could factor large numbers rapidly, threatening RSA. That is why cryptographers worldwide are now deploying post-quantum algorithms built on complex geometric lattices. Next lecture, we'll walk through the math behind Diffie-Hellman step by step."""


# ==============================================================================
# LISTENING MOCK TEST 7 PARTS
# ==============================================================================

LISTENING_MOCK_7_PARTS = [
    (1, "Part 1 · Everyday Conversations", L7_P1_AUDIO_SCRIPT, [
        ("gap_fill", "Questions 1-4. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER.", [
            (1, "The hotel guest is upgraded to a corner room on the ___ floor.", None, "sixth|6th", "B1"),
            (2, "The university library normally closes at ___ p.m. on weekdays.", None, "eleven|11|11:00", "B1"),
            (3, "The delayed 2:15 express train to Bristol will now depart from Platform ___.", None, "Four|4", "B1"),
            (4, "Finished pottery bowls will be ready for pickup in ___.", None, "two weeks|2 weeks", "B1"),
        ]),
        ("mcq", "Questions 5-8. Choose the correct answer A, B or C.", [
            (5, "Why was Mr. Mercer moved from his original room?", abc(
                "His booked standard room was overbooked by mistake.",
                "Quiet repainting is taking place on the fourth floor.",
                "He requested a quieter room closer to the coffee lounge."
            ), "b", "B1"),
            (6, "What is prohibited past the library entrance turnstiles?", abc(
                "Lidded water bottles",
                "Laptops and tablets",
                "Hot food"
            ), "c", "B1"),
            (7, "Why does the passenger decide NOT to take the commuter train on Platform One?", abc(
                "It reaches Bristol later than the delayed express train.",
                "Her ticket is invalid on stopping commuter services.",
                "It is also delayed by the signaling fault near Reading."
            ), "a", "B2"),
            (8, "What does the pottery workshop fee of 42 pounds include?", abc(
                "Clay, glaze, kiln firing, and aprons",
                "Clay and firing only, with aprons rented separately",
                "Morning coffee and a second beginner session"
            ), "a", "B1"),
        ]),
    ]),
    (2, "Part 2 · National Park Conservation Briefing", L7_P2_AUDIO_SCRIPT, [
        ("mcq", "Questions 9-12. Choose the correct answer A, B or C.", [
            (9, "Why did the state purchase the Pinecrest valley in 1968?", abc(
                "To expand recreational mountain-biking trails",
                "To protect the drinking water supply for nearby towns",
                "To preserve a historic timber-logging museum"
            ), "b", "B1"),
            (10, "Why is the Riverside Loop closed to volunteers today?", abc(
                "Spring snowmelt washed out a wooden footbridge.",
                "Engineers are repaving the main visitor parking lot.",
                "A wildlife survey is tracking nesting birds along the river."
            ), "a", "B1"),
            (11, "What must Crew A avoid doing near the creek bank?", abc(
                "Stacking cut brush at the trailhead",
                "Pulling out invasive Scotch broom shrubs",
                "Digging within two meters of the water"
            ), "c", "B2"),
            (12, "Why must volunteers wear high-visibility vests on the ridge?", abc(
                "Park rangers are conducting chainsaw clearing nearby.",
                "Mountain bikers share the lower connector path on Saturdays.",
                "Thick afternoon fog often reduces visibility above the treeline."
            ), "b", "B2"),
        ]),
        ("tfng", "Questions 13-16. Do the statements agree with the speaker? True, False or Not Given.", [
            (13, "Pinecrest National Park covers forty-eight square kilometers.", TFNG, "true", "B1"),
            (14, "Volunteers can refill their water bottles at a tap at Timberline Shelter.", TFNG, "false", "B2"),
            (15, "Most of today's conservation volunteers are university forestry students.", TFNG, "ng", "B2"),
            (16, "Next month the park plans to release a mobile app for logging wildflower blooms.", TFNG, "true", "B2"),
        ]),
    ]),
    (3, "Part 3 · Academic Discussion (Solar Microgrids & Storage)", L7_P3_AUDIO_SCRIPT, [
        ("mcq", "Questions 17-24. Choose the correct answer A, B or C.", [
            (17, "What enabled the Oakridge microgrid to keep power on during January's ice storm?", abc(
                "Rooftop solar panels generated full output despite snow.",
                "Automated pre-storm grid charging filled the battery bank to 95%.",
                "Backup diesel generators supplied the village for 72 hours."
            ), "b", "B2"),
            (18, "Why did Liam conclude vanadium flow batteries were impractical for a 300-home village?", abc(
                "They degrade too quickly under daily cycling.",
                "Their upfront cost and tank footprint are too large for small towns.",
                "They cannot provide more than two hours of backup power."
            ), "b", "C1"),
            (19, "How did engineers fix midday over-voltage trips at the far end of the feeder line?", abc(
                "By upgrading smart inverters to absorb reactive power",
                "By replacing all overhead neighborhood power cables",
                "By disconnecting rooftop solar arrays at noon"
            ), "a", "C1"),
            (20, "How was the billing dispute among Oakridge residents resolved?", abc(
                "By switching from a flat fee to a time-of-use tariff",
                "By making electricity free for households with large roofs",
                "By transferring billing control back to the regional utility"
            ), "a", "B2"),
            (21, "Which two errors did Dr. Patel find in the students' payback model?", abc(
                "Wrong solar panel tilt angles and missing winter snowfall data",
                "Ignoring future battery price drops and omitting enclosure insurance",
                "Overestimating electricity demand and forgetting inverter costs"
            ), "b", "C1"),
            (22, "What does Dr. Patel advise the students to shorten in their presentation?", abc(
                "The live inverter simulation",
                "The Oakridge ice-storm case study",
                "The history of early twentieth-century rural electrification"
            ), "c", "B2"),
            (23, "In Liam's view, when do vanadium flow batteries still make good sense?", abc(
                "For industrial sites requiring twelve-hour backup",
                "For remote mountain cabins with limited space",
                "For suburban homes needing short two-hour evening boosts"
            ), "a", "B2"),
            (24, "What will Liam and Maya do tonight before Thursday's symposium?", abc(
                "Interview more Oakridge residents about their monthly bills",
                "Update the payback model and trim the historical slides",
                "Run a new storm simulation on vanadium flow tanks"
            ), "b", "B2"),
        ]),
    ]),
    (4, "Part 4 · Cognitive Biases in Economic Decision-Making", L7_P4_AUDIO_SCRIPT, [
        ("gap_fill", "Questions 25-35. Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER.", [
            (25, "Instead of rational calculation, human brains rely on mental shortcuts called ___.", None, "heuristics", "B2"),
            (26, "Psychologists Daniel Kahneman and Amos Tversky documented systematic errors in the ___.", None, "1970s", "B1"),
            (27, "Loss aversion shows that losing $100 hurts roughly ___ as much as gaining $100 feels good.", None, "twice", "B2"),
            (28, "Going to a concert while sick because you already paid illustrates the ___ fallacy.", None, "sunk cost", "B2"),
            (29, "When estimating prices, people latch onto the first number they hear due to ___ bias.", None, "anchoring", "B2"),
            (30, "Placing a $300 jacket beside a $70 shirt makes the shirt look like a ___.", None, "bargain", "B1"),
            (31, "Overvaluing immediate cash over larger future rewards is called ___ bias.", None, "present", "C1"),
            (32, "Richard Thaler and Cass Sunstein popularized designing helpful choice defaults as a ___.", None, "nudge", "B2"),
            (33, "Switching retirement plans to automatic opt-out can lift participation to nearly ___ percent.", None, "ninety|90", "B2"),
            (34, "Investors who seek only upbeat articles after buying shares show ___ bias.", None, "confirmation", "B2"),
            (35, "Researchers advise using cooling-off periods, checklists, and automated monthly ___.", None, "transfers", "B2"),
        ]),
    ]),
]


# ==============================================================================
# LISTENING MOCK TEST 8 PARTS
# ==============================================================================

LISTENING_MOCK_8_PARTS = [
    (1, "Part 1 · Everyday Conversations", L8_P1_AUDIO_SCRIPT, [
        ("gap_fill", "Questions 1-4. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER.", [
            (1, "Kevin's dental appointment is booked for Thursday morning at ___.", None, "9:40|nine-forty", "B1"),
            (2, "Ms. Singh still has ___ pounds left to pay when collecting her rare book.", None, "95|ninety-five", "B1"),
            (3, "The passenger upgrades to Row ___ in Premium Economy.", None, "Fourteen|14", "B1"),
            (4, "The shorter museum audio tour lasts ___ minutes.", None, "45|forty-five", "B1"),
        ]),
        ("mcq", "Questions 5-8. Choose the correct answer A, B or C.", [
            (5, "Why does the dental receptionist ask Kevin to arrive ten minutes early?", abc(
                "To complete a routine X-ray before seeing Dr. Evans",
                "To update his contact details at reception",
                "To wait for a cancellation slot"
            ), "b", "B1"),
            (6, "When does Bellweather Rare Books close on Saturdays?", abc(
                "At 4:00 p.m.",
                "At 6:00 p.m.",
                "It is closed all day on Saturdays."
            ), "a", "B1"),
            (7, "How does the passenger pay for his flight seat upgrade?", abc(
                "With 140 pounds by credit card",
                "With a free frequent-flyer voucher",
                "With 12,000 frequent-flyer miles"
            ), "c", "B2"),
            (8, "Where should visitors return the museum audio guide handset?", abc(
                "At the Roman Foundations room desk",
                "In the blue return bin by the gift shop exit",
                "At the upstairs marble staircase landing"
            ), "b", "B1"),
        ]),
    ]),
    (2, "Part 2 · University Annual Career Fair Orientation", L8_P2_AUDIO_SCRIPT, [
        ("mcq", "Questions 9-12. Choose the correct answer A, B or C.", [
            (9, "How many employers are attending this year's Career Fair?", abc(
                "Eighteen",
                "Forty-five",
                "Ninety-four"
            ), "c", "B1"),
            (10, "Where should students go to meet healthcare and sustainability recruiters?", abc(
                "Zone Blue on the left side",
                "Zone Green down the center",
                "Zone Gold along the right wall"
            ), "b", "B1"),
            (11, "Why are students told NOT to enter the curtained booths behind Zone Gold?", abc(
                "They are reserved for pre-booked fifteen-minute interviews.",
                "Recruiters use those rooms for private lunch breaks.",
                "Only graduate alumni are permitted inside."
            ), "a", "B2"),
            (12, "How do most employers at the fair collect student resumes?", abc(
                "By collecting paper copies at each table",
                "Through QR codes that upload profiles to their portal",
                "Via email after the salary workshop"
            ), "b", "B2"),
        ]),
        ("tfng", "Questions 13-16. Do the statements agree with the speaker? True, False or Not Given.", [
            (13, "The free LinkedIn headshot studio is shortest on wait times around 12:15.", TFNG, "true", "B2"),
            (14, "Students are allowed to carry coffee cups onto the main pavilion floor.", TFNG, "false", "B1"),
            (15, "Most employers at the fair are offering remote-only internships.", TFNG, "ng", "B2"),
            (16, "A silver star on the map marks employers sponsoring international work visas.", TFNG, "true", "B2"),
        ]),
    ]),
    (3, "Part 3 · Academic Discussion (Ecological Rewilding)", L8_P3_AUDIO_SCRIPT, [
        ("mcq", "Questions 17-24. Choose the correct answer A, B or C.", [
            (17, "What does Chloe say recent Yellowstone research shows about river recovery?", abc(
                "Wolves alone restored all willow thickets within two years.",
                "Recovery also depended on beaver dams and the end of droughts.",
                "Elk populations increased sharply after wolf reintroduction."
            ), "b", "B2"),
            (18, "Why are after-the-fact livestock payouts unpopular with European farmers?", abc(
                "Paperwork takes months and excludes stress or lost breeding stock.",
                "Governments refuse to compensate sheep losses.",
                "Payouts only apply inside national park boundaries."
            ), "a", "C1"),
            (19, "Which preventive measures does Omar say work better in European farmland?", abc(
                "Expanding highway tunnels for wolves",
                "Electric fencing and livestock guardian dogs",
                "Relocating all sheep flocks indoors year-round"
            ), "b", "B2"),
            (20, "How do wolves' hunting habits differ from human hunters according to Chloe?", abc(
                "Wolves mostly target sick, very young, or elderly deer.",
                "Wolves selectively hunt prime adult stags.",
                "Wolves avoid deer completely when beavers are present."
            ), "a", "B2"),
            (21, "When does Chloe say regulated human culling remains necessary?", abc(
                "In dense regions where apex predators cannot hold large territories",
                "Whenever winter snow-track counts are unavailable",
                "In every national park with willow thickets"
            ), "a", "C1"),
            (22, "What methodological flaw did Dr. Harrison notice in Omar's six case studies?", abc(
                "Three studies omitted sheep predation statistics entirely.",
                "Three used winter snow tracks while three used summer camera traps without calibration.",
                "All six studies were conducted before 2000."
            ), "b", "C1"),
            (23, "What does Dr. Harrison advise the students to reduce in their paper?", abc(
                "Their Yellowstone hydrology citations",
                "Their four-page summary of nineteenth-century eradication laws",
                "Their evaluation of electric fencing costs"
            ), "b", "B2"),
            (24, "What new section will Chloe and Omar expand instead?", abc(
                "How GPS collars give shepherds early warnings when wolves approach",
                "How beaver dams affect highway drainage",
                "How camera traps measure deer antler size"
            ), "a", "B2"),
        ]),
    ]),
    (4, "Part 4 · History and Evolution of Cryptography", L8_P4_AUDIO_SCRIPT, [
        ("gap_fill", "Questions 25-35. Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER.", [
            (25, "In symmetric encryption, both sender and receiver share the same secret ___.", None, "key", "B1"),
            (26, "The Caesar cipher can be broken quickly by testing all ___ possible shifts.", None, "25|twenty-five", "B2"),
            (27, "In the ninth century, Al-Kindi defeated substitution ciphers using ___ analysis.", None, "frequency", "B2"),
            (28, "For three centuries, the polyalphabetic ___ cipher was called indecipherable.", None, "Vigenere", "C1"),
            (29, "Germany's Enigma machine scrambled letters using rotating wired wheels called ___.", None, "rotors", "B2"),
            (30, "Codebreakers at Bletchley Park tested Enigma settings on machines called ___.", None, "Bombes", "C1"),
            (31, "In 1976, Diffie and Hellman solved the problem of public key ___.", None, "exchange", "B2"),
            (32, "In RSA, a ___ key locks messages openly while a private key unlocks them.", None, "public", "B2"),
            (33, "RSA relies on the difficulty of ___ the product of two huge primes.", None, "factoring", "C1"),
            (34, "Web traffic under ___ combines public-key setup with fast symmetric AES.", None, "HTTPS", "B2"),
            (35, "Future quantum computers threaten RSA, driving a shift to geometric ___.", None, "lattices", "C1"),
        ]),
    ]),
]
