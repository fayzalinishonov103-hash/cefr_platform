def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]

MAP_LETTERS = [[c, c] for c in "ABCDEFGH"]


DTM_LISTENING_8_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Woman: Excuse me, is the science museum open on Mondays?
Man: No, we're closed every Monday for maintenance, but we're open Tuesday through Sunday from nine in the morning until six in the evening.
Woman: Got it, I'll come back tomorrow then.

Extract 2:
Announcer: Attention passengers at Central Bus Terminal. The 14:30 coach to Samarkand will now depart from Bay 7 instead of Bay 3 due to roadworks near the main exit. Please proceed to Bay 7 immediately.

Extract 3:
Man: Did you enjoy the photography workshop on Saturday?
Woman: Honestly, the instructor was brilliant, and I learned a lot about lighting. The only downside was that the room was freezing because the heating wasn't working.
Man: Oh no, that must have been uncomfortable.

Extract 4:
Woman: Hi, I'm calling about the apartment advertised on Green Street. Is it still available?
Man: Yes, it is. It has two bedrooms and a small balcony, though parking isn't included. Would you like to view it on Wednesday at four?
Woman: Wednesday at four works great for me.

Extract 5:
Man: Have you packed everything for our camping trip?
Woman: Almost! I've got the tent, sleeping bags, and the portable stove. Could you grab a couple of torches from the garage? We'll need them after dark.
Man: Sure, I'll get them right now.

Extract 6:
Announcer: Welcome to Metro Supermarket. Today only, all organic apples and pears in the produce aisle are twenty percent off. Don't forget to scan your loyalty card at the checkout to collect double points.

Extract 7:
Woman: How is your new job at the architectural firm going?
Man: It's challenging, especially learning the new design software, but my colleagues have been really supportive. The commute is only fifteen minutes by bike, which is a huge plus.

Extract 8:
Man: Hey Mia, are we still meeting at the café at noon to study for the chemistry exam?
Woman: Actually, the café is packed today. Let's meet in Study Room B on the third floor of the library instead—it's much quieter.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "When is the science museum closed?",
                        abc("On Sundays", "On Mondays", "On Tuesdays"),
                        "b",
                        "B1",
                    ),
                    (
                        2,
                        "Why has the coach to Samarkand moved to Bay 7?",
                        abc("The coach arrived late", "There are roadworks near the exit", "Bay 3 is being cleaned"),
                        "b",
                        "B1",
                    ),
                    (
                        3,
                        "What problem did the woman experience at the workshop?",
                        abc("The instructor was unhelpful", "The lighting was too dim", "The room was very cold"),
                        "c",
                        "B1",
                    ),
                    (
                        4,
                        "What does the apartment on Green Street lack?",
                        abc("A balcony", "A second bedroom", "A parking space"),
                        "c",
                        "B1",
                    ),
                    (
                        5,
                        "What does the woman ask the man to bring from the garage?",
                        abc("Sleeping bags", "Torches", "A portable stove"),
                        "b",
                        "B1",
                    ),
                    (
                        6,
                        "What special offer is available today at Metro Supermarket?",
                        abc("Twenty percent off organic apples and pears", "Free loyalty cards at checkout", "Half-price bakery items"),
                        "a",
                        "B1",
                    ),
                    (
                        7,
                        "What does the man say is a major advantage of his new job?",
                        abc("The design software is easy", "His commute is short", "He works from home"),
                        "b",
                        "B2",
                    ),
                    (
                        8,
                        "Where does Mia suggest meeting instead of the café?",
                        abc("The chemistry lab", "The ground-floor lobby", "Library Study Room B"),
                        "c",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Youth Coding Bootcamp Registration",
        """Narrator: Part 2. You will hear a telephone conversation between a student and a coordinator about registering for a summer coding bootcamp. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Woman: Hello, Horizon Tech Academy, Sarah speaking. How can I help you?
Man: Hi Sarah, I'd like to sign up for the summer coding bootcamp next month.
Woman: Wonderful! Let me take a few details. First, what's your full name?
Man: It's Timur Karimov.
Woman: Thanks, Timur. Which track are you interested in? We offer Web Development and Data Science.
Man: I'd like to join the Python track for Data Science, please.
Woman: Great choice. The bootcamp runs for six weeks, starting on the tenth of July. Classes are held every Tuesday and Thursday morning.
Man: What time do the sessions start?
Woman: They begin at nine thirty and finish at twelve thirty. You'll need to bring your own laptop, though we provide all the software licences free of charge.
Man: That's fine, I have a laptop. Where exactly is the academy located?
Woman: We're at 48 Silkroad Boulevard, right next to the central post office. Just go up to the fourth floor when you arrive.
Man: Got it. And how much is the registration fee?
Woman: For students under twenty-two, the discounted fee is 150 dollars, which covers all course materials and the final certificate. You can pay online by Friday to reserve your seat.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Chosen bootcamp track: ___.", None, "Python", "B1"),
                    (10, "Duration of the bootcamp: ___ weeks.", None, "6", "B1"),
                    (11, "Start date: ___ July.", None, "10", "B1"),
                    (12, "Equipment each student must bring: a ___.", None, "laptop", "B1"),
                    (13, "Academy location: 48 ___ Boulevard.", None, "Silkroad", "B1"),
                    (14, "Discounted student fee: ___ dollars.", None, "150", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Learning a Musical Instrument",
        """Narrator: Part 3. You will hear four different people talking about learning to play a musical instrument as adults. For questions 15 to 18, choose from the list A to F what each speaker says was their main reason or experience. There are two extra letters you do not need to use.

Speaker 1:
Man: I started learning the acoustic guitar at thirty-five, mostly because my job in finance is super intense. Sitting down for twenty minutes each evening to practice chords completely clears my head. It's become my favourite way to unwind and forget about spreadsheets and deadlines.

Speaker 2:
Woman: When I signed up for violin lessons, I assumed I'd be playing simple melodies within a month. How wrong I was! Just holding the bow properly took weeks, and my fingers ached at first. Still, my teacher kept encouraging me, and once I got past that tough beginning, I really started enjoying it.

Speaker 3:
Man: I picked up the drums last year after joining a local community band. Honestly, the best part isn't even the music itself—it's the people I've met. We rehearse every Wednesday night, grab tea afterwards, and I've made some genuinely close friends in a city where I used to feel quite lonely.

Speaker 4:
Woman: I've always wanted to play the piano, so I finally bought an electric keyboard and started following structured video lessons online. Being able to pause, rewind, and practice at midnight with headphones on fits my unpredictable shift schedule at the hospital.""",
        None,
        [
            (
                "match",
                "Match each speaker (15-18) with the main point they make (A-F). There are two extra letters.",
                [
                    (
                        15,
                        "Speaker 1",
                        [
                            ["A", "Using music to relieve work-related stress"],
                            ["B", "Finding the initial physical technique harder than expected"],
                            ["C", "Building a new social circle through group rehearsals"],
                            ["D", "Appreciating flexible online practice around shift hours"],
                            ["E", "Performing on stage at a local charity concert"],
                            ["F", "Spending too much money on private lessons"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Using music to relieve work-related stress"],
                            ["B", "Finding the initial physical technique harder than expected"],
                            ["C", "Building a new social circle through group rehearsals"],
                            ["D", "Appreciating flexible online practice around shift hours"],
                            ["E", "Performing on stage at a local charity concert"],
                            ["F", "Spending too much money on private lessons"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Using music to relieve work-related stress"],
                            ["B", "Finding the initial physical technique harder than expected"],
                            ["C", "Building a new social circle through group rehearsals"],
                            ["D", "Appreciating flexible online practice around shift hours"],
                            ["E", "Performing on stage at a local charity concert"],
                            ["F", "Spending too much money on private lessons"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Using music to relieve work-related stress"],
                            ["B", "Finding the initial physical technique harder than expected"],
                            ["C", "Building a new social circle through group rehearsals"],
                            ["D", "Appreciating flexible online practice around shift hours"],
                            ["E", "Performing on stage at a local charity concert"],
                            ["F", "Spending too much money on private lessons"],
                        ],
                        "D",
                        "B2",
                    ),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Map Labelling — Tech Innovation Village",
        """Narrator: Part 4. You will hear a campus coordinator giving a tour briefing for visitors to the Tech Innovation Village. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome to the Tech Innovation Village! Let's look at your site map before we begin our tour. We are currently at the MAIN GATE at the bottom center of the map.

First, if you need to charge your devices or pick up a visitor badge, look just inside the MAIN GATE on the right-hand side of the main vertical walkway, in the south-center area. That's where our Visitor Reception is located.

Next, walk straight north along the main walkway toward the Central Plaza, which runs horizontally across the middle of the campus. Before you reach the Research Tower at the very top, look to the north-west corner, directly west of the Research Tower. That building is the Robotics Lab, where autonomous drones are tested.

Now, if you'd like to see our renewable energy projects, head to the center of the map where the Solar Canopy stands. Just north-east of the Solar Canopy, in the center-east area, is the Battery Testing Hub.

For startups and entrepreneurs, walk east along the Central Plaza toward the right edge of the map. On the far eastern side, just north of the Central Plaza, you'll find the Startup Incubator.

Finally, if you want to relax or grab lunch outdoors, head down to the south-west corner of the map. Just north of the Demo Lawn in that south-west corner is our Open-Air Cafeteria. Enjoy your visit!""",
        "/static/maps/dtm_map_8.png",
        [
            (
                "map",
                "Label the map of Tech Innovation Village. Choose the correct letter (A-H) for each facility.",
                [
                    (19, "Visitor Reception", MAP_LETTERS, "G", "B2"),
                    (20, "Robotics Lab", MAP_LETTERS, "A", "B2"),
                    (21, "Battery Testing Hub", MAP_LETTERS, "D", "B2"),
                    (22, "Startup Incubator", MAP_LETTERS, "E", "B2"),
                    (23, "Open-Air Cafeteria", MAP_LETTERS, "F", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Woman: Have you read the city council's new plan for pedestrianising Market Street?
Man: Yes, I saw it in the paper this morning. Personally, I think banning cars from the street will make it much safer for families and boost business for the cafés.
Woman: Some shopkeepers are worried that delivery vans won't be able to reach their stores, though.
Man: True, but the plan allows commercial deliveries between six and nine in the morning, before shoppers arrive. That seems like a fair compromise to me.

Extract 2:
Man: Welcome to Science Today. With me is Dr. Elena Vance, a marine biologist studying coral reefs. Elena, what makes deep-water corals different from shallow ones?
Woman: Well, unlike shallow corals that rely on sunlight and algae, deep-water corals live hundreds of metres below the surface in complete darkness. They survive by catching tiny drifting organisms from ocean currents.
Man: Are they also threatened by climate change?
Woman: Yes, rising ocean acidity weakens their skeletons, making them grow much more slowly.

Extract 3:
Woman: Did you hear that our university library is extending its exam-season hours?
Man: Really? Until how late?
Woman: Starting next Monday, the ground and second floors will stay open twenty-four hours a day for three weeks. You'll just need to tap your student ID card at the main entrance after ten p.m.
Man: That's brilliant! I always focus best late at night, and my flatmates play loud music until midnight.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "How does the man feel about pedestrianising Market Street?",
                        abc(
                            "He thinks it will hurt local cafés",
                            "He supports it for safety and business reasons",
                            "He believes cars should be allowed all day",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        25,
                        "How does the council plan to handle shop deliveries?",
                        abc(
                            "By allowing vans early in the morning",
                            "By building an underground tunnel",
                            "By banning all deliveries on weekdays",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        26,
                        "How do deep-water corals obtain their food?",
                        abc(
                            "Through sunlight and surface algae",
                            "By trapping tiny organisms from currents",
                            "By absorbing minerals from sea vents",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "What effect does ocean acidity have on deep-water corals?",
                        abc(
                            "It changes their colour completely",
                            "It forces them to move to shallow water",
                            "It weakens their skeletons and slows growth",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        28,
                        "What is required to enter the library after 10:00 p.m.?",
                        abc(
                            "A special paper permit",
                            "A student ID card",
                            "Advance online registration",
                        ),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "Why is the man pleased about the extended library hours?",
                        abc(
                            "He studies better late at night when his flat is noisy",
                            "He has early morning classes every day",
                            "He needs to borrow rare books overnight",
                        ),
                        "a",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — Urban Heat Islands",
        """Narrator: Part 6. You will hear part of an environmental science lecture about urban heat islands. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good morning, everyone. Today we're going to examine a phenomenon that affects almost every major city in the world: the urban heat island effect.

Simply put, an urban heat island occurs when a city experiences significantly warmer temperatures than the surrounding rural countryside. On average, densely built cities can be between one and three degrees Celsius warmer during the day, and sometimes up to twelve degrees warmer at night.

Why does this happen? The primary cause is the materials used in urban construction. Dark surfaces such as asphalt roads and tar roofs absorb a huge amount of solar radiation throughout the afternoon. Unlike soil or grass, concrete and asphalt store this heat and release it very slowly after sunset.

Another major factor is the lack of vegetation. In rural areas, trees and plants cool the air naturally through a process called transpiration, where moisture evaporates from leaves. When cities replace forests and fields with buildings, this natural cooling mechanism disappears.

Additionally, human activities generate what we call waste heat. Air conditioners, vehicle engines, and industrial factories all pump extra warmth directly into city streets, especially during peak summer months.

Fortunately, urban planners have effective solutions. One popular approach is installing cool roofs coated with reflective white paint, which bounces sunlight back into the atmosphere. Cities are also expanding green corridors—chains of parks and street trees—that can lower local air temperatures by several degrees.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "Cities can be up to ___ degrees Celsius warmer than rural areas at night.", None, "12", "B2"),
                    (31, "Dark surfaces like ___ roads absorb large amounts of solar radiation.", None, "asphalt", "B2"),
                    (32, "Plants cool the air naturally through a process called ___.", None, "transpiration", "C1"),
                    (33, "Vehicles and air conditioners produce ___ that warms city streets.", None, "waste heat", "B2"),
                    (34, "Reflective white coatings are used on ___ to bounce sunlight away.", None, "cool roofs", "B2"),
                    (35, "Planners plant parks and street trees to create ___.", None, "green corridors", "C1"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_9_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Man: Excuse me, where can I buy a SIM card for my phone?
Woman: There's a mobile kiosk just past the baggage claim area, next to the currency exchange desk. It's open twenty-four hours.
Man: Great, thank you so much!

Extract 2:
Announcer: Attention all gym members. The swimming pool will be closed this Thursday from 1:00 p.m. to 4:00 p.m. for filter maintenance. The fitness studio and sauna will remain open as usual.

Extract 3:
Woman: Did you finish watching that documentary about space exploration?
Man: Yeah, I watched the whole thing last night. The footage from Mars was incredible, though I thought the narrator spoke a bit too fast during the technical parts.

Extract 4:
Man: Hello, I ordered a winter jacket online five days ago, and it still hasn't arrived.
Woman: Let me check your tracking number. Ah, it looks like the parcel was delayed at the regional depot due to heavy snow, but it's out for delivery today.

Extract 5:
Woman: Are we still having the team meeting in Conference Room 2?
Man: No, the projector in Room 2 is broken, so we've moved to the Boardroom on the fifth floor. I just sent everyone an updated calendar invite.

Extract 6:
Announcer: Dear passengers, welcome aboard Express Train 108 to Bukhara. Our café car, located in Coach 4, is now serving hot tea, coffee, and freshly made sandwiches.

Extract 7:
Man: Why did you decide to switch from cycling to taking the tram?
Woman: Well, I loved cycling in spring, but with the freezing wind lately, the tram is much warmer, and I can read my book during the ride.

Extract 8:
Woman: Hey, did you remember to water the office plants before leaving yesterday?
Man: Oh no, it completely slipped my mind! I was rushing to catch the five-thirty bus. I'll do it as soon as I get in.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "Where is the mobile kiosk located?",
                        abc("Outside the main terminal", "Next to the currency exchange desk", "Inside the departure lounge"),
                        "b",
                        "B1",
                    ),
                    (
                        2,
                        "Which facility will be closed on Thursday afternoon?",
                        abc("The swimming pool", "The fitness studio", "The sauna"),
                        "a",
                        "B1",
                    ),
                    (
                        3,
                        "What criticism does the man make of the documentary?",
                        abc("The footage was blurry", "It was too short", "The narrator spoke too quickly"),
                        "c",
                        "B1",
                    ),
                    (
                        4,
                        "Why was the man's parcel delayed?",
                        abc("It was sent to the wrong address", "Heavy snow delayed it at the depot", "The jacket was out of stock"),
                        "b",
                        "B1",
                    ),
                    (
                        5,
                        "Why was the team meeting moved to the Boardroom?",
                        abc("Room 2 was too small", "The projector in Room 2 is broken", "Another team booked Room 2"),
                        "b",
                        "B1",
                    ),
                    (
                        6,
                        "Where can train passengers buy hot drinks and sandwiches?",
                        abc("In Coach 4", "In Coach 1", "At the next station"),
                        "a",
                        "B1",
                    ),
                    (
                        7,
                        "Why does the woman prefer taking the tram right now?",
                        abc("Her bicycle needs repair", "It is warmer and she can read", "The tram ticket is free"),
                        "b",
                        "B1",
                    ),
                    (
                        8,
                        "Why did the man forget to water the plants?",
                        abc("He left early for a meeting", "He couldn't find the watering can", "He hurried to catch his bus"),
                        "c",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Community Volunteer Clean-Up Day",
        """Narrator: Part 2. You will hear an organiser speaking to a volunteer about a local river clean-up event. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Woman: Hi there! Thanks for calling the Green Valley Volunteer Centre. Are you interested in this Saturday's river clean-up?
Man: Yes, I'd love to help out. Could you tell me what time we start?
Woman: We're meeting at eight o'clock in the morning at the Riverside Car Park, right beside the wooden footbridge.
Man: Got it. Should I bring my own gloves or rubbish bags?
Woman: No need—we'll provide heavy-duty gloves, litter pickers, and bags. However, please wear sturdy boots because the riverbank can be quite muddy.
Man: Good tip, I'll wear my hiking boots. How long will the clean-up last?
Woman: We'll work until about twelve noon, and then everyone is invited to a free picnic lunch at the community pavilion.
Man: That sounds lovely! Is there a team leader I should look for when I arrive?
Woman: Yes, ask for Marcus—he'll be wearing a bright orange vest and checking names off the list.
Man: And how many volunteers are expected to attend?
Woman: So far, 45 people have signed up, which is our biggest group yet! Oh, and don't forget to bring a reusable water bottle so you can refill it at our water station.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Meeting time on Saturday: ___ a.m.", None, "8", "B1"),
                    (10, "Meeting point: Riverside Car Park, beside the wooden ___.", None, "footbridge", "B1"),
                    (11, "Recommended footwear: sturdy ___.", None, "boots", "B1"),
                    (12, "Free meal provided after the clean-up: ___.", None, "lunch", "B1"),
                    (13, "Team leader's name: ___.", None, "Marcus", "B1"),
                    (14, "Number of volunteers signed up so far: ___.", None, "45", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Switching to a Plant-Based Diet",
        """Narrator: Part 3. You will hear four different people talking about why they changed their eating habits to include more plant-based meals. For questions 15 to 18, choose from the list A to F what each speaker says. There are two extra letters you do not need to use.

Speaker 1:
Woman: I never planned to give up meat completely, but after my doctor warned me about my high cholesterol last year, I decided to cut back. Within six months of eating mostly beans, vegetables, and whole grains, my blood test results improved dramatically, and I have so much more energy in the mornings.

Speaker 2:
Man: For me, the biggest surprise was my grocery bill. I used to spend a fortune on steaks and packaged meats every week. Once I learned how to cook simple lentil curries and chickpea stews, my weekly food spending dropped by nearly a third without me feeling hungry.

Speaker 3:
Woman: I grew up on a small farm, so I've always cared deeply about nature. Reading a report about how much water and land livestock farming requires really opened my eyes. Choosing plant-based dishes a few days a week feels like a practical way I can shrink my carbon footprint.

Speaker 4:
Man: Honestly, cooking used to bore me—I just grilled chicken and boiled pasta every night. Exploring plant-based recipes forced me to experiment with spices, herbs, and ingredients I'd never touched before, like tahini and roasted squash. Now cooking dinner is the most creative part of my day.""",
        None,
        [
            (
                "match",
                "Match each speaker (15-18) with the main point they make (A-F). There are two extra letters.",
                [
                    (
                        15,
                        "Speaker 1",
                        [
                            ["A", "Improving personal health indicators"],
                            ["B", "Saving a noticeable amount of money on groceries"],
                            ["C", "Reducing environmental impact"],
                            ["D", "Discovering a new passion for creative cooking"],
                            ["E", "Following a family tradition"],
                            ["F", "Finding it difficult to eat out with friends"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Improving personal health indicators"],
                            ["B", "Saving a noticeable amount of money on groceries"],
                            ["C", "Reducing environmental impact"],
                            ["D", "Discovering a new passion for creative cooking"],
                            ["E", "Following a family tradition"],
                            ["F", "Finding it difficult to eat out with friends"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Improving personal health indicators"],
                            ["B", "Saving a noticeable amount of money on groceries"],
                            ["C", "Reducing environmental impact"],
                            ["D", "Discovering a new passion for creative cooking"],
                            ["E", "Following a family tradition"],
                            ["F", "Finding it difficult to eat out with friends"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Improving personal health indicators"],
                            ["B", "Saving a noticeable amount of money on groceries"],
                            ["C", "Reducing environmental impact"],
                            ["D", "Discovering a new passion for creative cooking"],
                            ["E", "Following a family tradition"],
                            ["F", "Finding it difficult to eat out with friends"],
                        ],
                        "D",
                        "B2",
                    ),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Map Labelling — Highland Eco-Reserve",
        """Narrator: Part 4. You will hear a park ranger explaining the layout of Highland Eco-Reserve to a group of hikers. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Good morning, hikers! Before we set off into Highland Eco-Reserve, take a moment to check your trail map. We are standing right now at the TRAILHEAD GATE at the bottom center.

First, if you need to fill your water bottles or use the toilets before climbing, head straight through the gate. Just inside on your right—in the south-center area east of the main vertical walkway—is the Ranger Station.

Next, for birdwatchers, walk all the way north to the Lookout Tower at the top of the map. Directly east of the Lookout Tower, in the north-east corner, you'll find the Eagle Viewing Deck, which offers panoramic views of the valley.

If you're interested in local wildflowers, head back down to the Ridge Trail that runs horizontally across the middle of the reserve. On the mid-west side, just north of the Ridge Trail, is the Alpine Flora Garden.

Now, if you'd like to take a break near the center, look at the Campfire Circle. Just north-east of the Campfire Circle, in the center-east area, is our Covered Picnic Shelter.

Finally, for those returning at the end of the day who want to camp overnight, head to the far south-east corner of the map. Right there in the south-east corner is the Eco-Campsite. Have a safe and wonderful hike!""",
        "/static/maps/dtm_map_9.png",
        [
            (
                "map",
                "Label the map of Highland Eco-Reserve. Choose the correct letter (A-H) for each facility.",
                [
                    (19, "Ranger Station", MAP_LETTERS, "G", "B2"),
                    (20, "Eagle Viewing Deck", MAP_LETTERS, "B", "B2"),
                    (21, "Alpine Flora Garden", MAP_LETTERS, "C", "B2"),
                    (22, "Covered Picnic Shelter", MAP_LETTERS, "D", "B2"),
                    (23, "Eco-Campsite", MAP_LETTERS, "H", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Man: Did you see that our town is launching a bike-sharing scheme next month?
Woman: Yes! They're installing twenty docking stations near train stations and university buildings. I think it's a great idea, especially since short trips under thirty minutes will be free for annual pass holders.
Man: That sounds reasonable. How much is the annual pass?
Woman: Forty dollars for the whole year. The only catch is that you have to register online with a local address.

Extract 2:
Woman: Today on Book Club Radio, we're talking to novelist Daniel Brooks about his new historical thriller. Daniel, where do you do most of your research?
Man: People assume I spend months in dusty archives, and I do visit them sometimes, but honestly, old local newspapers are my favourite source. They capture everyday details—like weather, slang, and prices—that history textbooks leave out.
Woman: And how long did it take to write this book?
Man: About eighteen months from the first outline to the final draft.

Extract 3:
Man: Hi Claire, have you booked our flights for the conference in Berlin yet?
Woman: Not yet. I looked this morning, and the direct morning flight has doubled in price since last week.
Man: Oh no! What about flying the evening before?
Woman: Actually, there's a late-afternoon flight on Tuesday that's much cheaper, and it lands at seven p.m., which gives us plenty of time to check into the hotel and get a good night's sleep.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "What benefit do annual pass holders get in the bike-sharing scheme?",
                        abc(
                            "Free helmets at every station",
                            "Free rides lasting under 30 minutes",
                            "Priority access during rush hour",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        25,
                        "What is required to buy an annual pass?",
                        abc(
                            "A student ID card",
                            "A local address for online registration",
                            "A security deposit of forty dollars",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        26,
                        "Why does Daniel Brooks prefer using old local newspapers for research?",
                        abc(
                            "They are easier to find than textbooks",
                            "They include everyday details omitted from textbooks",
                            "They contain interviews with famous historians",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "How long did Daniel take to complete his latest novel?",
                        abc("Six months", "Twelve months", "Eighteen months"),
                        "c",
                        "B1",
                    ),
                    (
                        28,
                        "Why hasn't Claire booked the direct morning flight yet?",
                        abc(
                            "It has become much more expensive",
                            "It was cancelled by the airline",
                            "It leaves too early for them",
                        ),
                        "a",
                        "B1",
                    ),
                    (
                        29,
                        "What alternative does Claire suggest?",
                        abc(
                            "Taking a train to Berlin",
                            "Flying on Tuesday late afternoon",
                            "Attending the conference online",
                        ),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — Ancient Silk Road Caravanserais",
        """Narrator: Part 6. You will hear part of a history lecture about caravanserais along the ancient Silk Road. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good afternoon, class. Last week we traced the main trade routes of the Silk Road across Central Asia. Today we'll look at the remarkable roadside inns that made long-distance overland trade possible: caravanserais.

A caravanserai was essentially a fortified guesthouse built along major trade routes, typically spaced about thirty kilometres apart. Why thirty kilometres? Because that was the average distance a heavily loaded camel caravan could travel in a single day before needing water and rest.

Architecturally, most caravanserais shared a practical design. They were built around a large open courtyard, surrounded by thick stone or brick walls with only one main entrance. That single heavy gate could be locked at night to protect merchants and their valuable silk, spices, and silver from bandits.

Inside, the ground floor consisted of vaulted stables for horses and camels, as well as storage rooms for cargo. Upstairs, small private chambers provided sleeping quarters for the travellers. Many larger caravanserais even included a bathhouse and a prayer hall.

Perhaps the most fascinating rule of these inns was their hospitality system. In many regions, travellers of any nationality or religion could stay for up to three days completely free of charge, funded by local rulers who wanted to encourage trade.

Beyond shelter, caravanserais served as vital hubs of cultural exchange. Over evening meals, merchants from China, Persia, and the Mediterranean shared news, maps, and medical knowledge—turning these desert stopovers into engines of global connection.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "Caravanserais were typically spaced about ___ kilometres apart.", None, "30", "B2"),
                    (31, "This distance matched what a ___ caravan could travel in one day.", None, "camel", "B2"),
                    (32, "Thick walls and a single ___ protected merchants from bandits at night.", None, "gate", "B2"),
                    (33, "The ground floor held stables for animals and rooms for ___.", None, "cargo", "B2"),
                    (34, "Travellers could often stay free of charge for up to ___ days.", None, "3", "B2"),
                    (35, "Merchants exchanged news, maps, and ___ during their stay.", None, "medical knowledge", "C1"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_10_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Woman: Excuse me, does this bus go to the National Stadium?
Man: No, you want the number 12 bus. This is the number 7, which heads toward the university campus. Just wait at this same stop—the 12 comes every ten minutes.
Woman: Thanks for letting me know!

Extract 2:
Announcer: Attention visitors at City Art Gallery. The photography exhibition in Hall B will close in twenty minutes. Please make your way to the ground-floor gift shop or the main exit before six o'clock.

Extract 3:
Man: How was your first Spanish class?
Woman: Really fun! There are only eight students in the group, so everyone got plenty of time to practice speaking. I was a bit nervous at first, but the teacher made us feel relaxed right away.

Extract 4:
Woman: Hi, I'd like to book a table for four tonight at seven thirty.
Man: I'm sorry, we're completely full at seven thirty. We do have a table available at six fifteen, or another one at eight forty-five.
Woman: Let's take eight forty-five, please.

Extract 5:
Man: Have you seen my sunglasses anywhere? I thought I left them on the kitchen counter.
Woman: I saw a pair on the coffee table in the living room next to your car keys.
Man: Oh, right! I was reading the paper there earlier. Thanks!

Extract 6:
Announcer: Passengers on Flight 215 to Tashkent, please have your boarding passes and passports ready. Priority boarding for families with young children will begin at Gate 5 in five minutes.

Extract 7:
Woman: Are you going to buy that new laptop we looked at yesterday?
Man: I decided to wait until next month. The shop assistant told me there's a big back-to-school sale starting in September, and the same model will be fifteen percent cheaper.

Extract 8:
Man: Hi Nadia, why didn't you come to tennis practice yesterday evening?
Woman: I really wanted to, but I twisted my ankle while jogging in the park on Tuesday. The doctor told me to rest it for a week.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "Which bus does the woman need to take?",
                        abc("Number 7", "Number 10", "Number 12"),
                        "c",
                        "B1",
                    ),
                    (
                        2,
                        "What time does the City Art Gallery close?",
                        abc("5:20 p.m.", "5:40 p.m.", "6:00 p.m."),
                        "c",
                        "B1",
                    ),
                    (
                        3,
                        "Why did the woman enjoy her first Spanish class?",
                        abc("The textbook was easy", "The small class size gave everyone speaking time", "She already knew the other students"),
                        "b",
                        "B1",
                    ),
                    (
                        4,
                        "What time will the woman's restaurant table be ready?",
                        abc("6:15 p.m.", "7:30 p.m.", "8:45 p.m."),
                        "c",
                        "B1",
                    ),
                    (
                        5,
                        "Where did the woman see the man's sunglasses?",
                        abc("On the kitchen counter", "On the coffee table", "In his car"),
                        "b",
                        "B1",
                    ),
                    (
                        6,
                        "Who will board Flight 215 first at Gate 5?",
                        abc("Business class passengers", "Families with young children", "Passengers with connecting flights"),
                        "b",
                        "B1",
                    ),
                    (
                        7,
                        "Why is the man waiting until next month to buy a laptop?",
                        abc("A newer model is coming out", "He is waiting for a sale discount", "He hasn't saved enough yet"),
                        "b",
                        "B1",
                    ),
                    (
                        8,
                        "Why did Nadia miss tennis practice?",
                        abc("She injured her ankle", "She had to work late", "The court was flooded"),
                        "a",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Weekend Pottery Workshop",
        """Narrator: Part 2. You will hear a woman calling a local studio to ask about a weekend pottery workshop. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Man: Good morning, Clayworks Studio. How can I help you?
Woman: Hi, I saw your poster for the beginner pottery workshop this weekend and wanted to get a few details.
Man: Certainly! The workshop takes place on Sunday afternoon from two until five o'clock.
Woman: Great. Do I need any previous experience with clay?
Man: Not at all—it's designed specifically for complete beginners. In the first hour, our instructor will teach you how to shape a bowl on the wheel, and then you'll paint it with glaze.
Woman: That sounds fun! What should I wear?
Man: Casual clothes you don't mind getting dusty, and we'll give you an apron to wear over them.
Woman: How much does the session cost?
Man: It's 35 pounds per person, which includes all the clay, paint, and kiln firing.
Woman: Do I get to take my bowl home at the end of the day?
Man: Because the clay needs time to dry and bake in the kiln, your finished piece will be ready for collection in ten days.
Woman: Okay, no problem. Where is the studio located?
Man: We're at 16 Baker Lane, right behind the old cinema. If you'd like to book, I just need your email address to send the confirmation.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Day of the workshop: ___.", None, "Sunday", "B1"),
                    (10, "Item participants will make: a ___.", None, "bowl", "B1"),
                    (11, "Protective clothing provided by the studio: an ___.", None, "apron", "B1"),
                    (12, "Cost per person: ___ pounds.", None, "35", "B1"),
                    (13, "Time until finished piece is ready for collection: ___ days.", None, "10", "B1"),
                    (14, "Studio address: 16 ___ Lane.", None, "Baker", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Volunteering at a Local Animal Shelter",
        """Narrator: Part 3. You will hear four different people talking about their experience volunteering at a local animal shelter. For questions 15 to 18, choose from the list A to F what each speaker says. There are two extra letters you do not need to use.

Speaker 1:
Man: When I started volunteering at the shelter, I imagined spending all afternoon cuddling puppies. In reality, about eighty percent of my shift is scrubbing cages, sweeping floors, and washing food bowls. It's hard physical work, though I don't mind once I see how clean and comfortable the animals are.

Speaker 2:
Woman: I'm a shy person by nature, and I originally joined the shelter just to help the dogs. What I didn't expect was how much my confidence would grow. Talking to families who come in looking to adopt has really improved my communication skills.

Speaker 3:
Man: The hardest part for me isn't the early morning shifts—it's saying goodbye. You spend weeks walking a nervous dog and watching it learn to trust people, and when a lovely family finally adopts it, you feel both thrilled and a little heartbroken at the same time.

Speaker 4:
Woman: I work in marketing during the week, so I offered to run the shelter's social media page. Posting short videos and clear photos of the cats has doubled our adoption inquiries this year, which shows you don't have to be a vet to make a real difference.""",
        None,
        [
            (
                "match",
                "Match each speaker (15-18) with the main point they make (A-F). There are two extra letters.",
                [
                    (
                        15,
                        "Speaker 1",
                        [
                            ["A", "Being surprised by how much cleaning is involved"],
                            ["B", "Gaining confidence in talking to visitors"],
                            ["C", "Having mixed emotions when an animal is adopted"],
                            ["D", "Using professional skills to help the shelter online"],
                            ["E", "Deciding to adopt a pet of their own"],
                            ["F", "Struggling with the early weekend start times"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Being surprised by how much cleaning is involved"],
                            ["B", "Gaining confidence in talking to visitors"],
                            ["C", "Having mixed emotions when an animal is adopted"],
                            ["D", "Using professional skills to help the shelter online"],
                            ["E", "Deciding to adopt a pet of their own"],
                            ["F", "Struggling with the early weekend start times"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Being surprised by how much cleaning is involved"],
                            ["B", "Gaining confidence in talking to visitors"],
                            ["C", "Having mixed emotions when an animal is adopted"],
                            ["D", "Using professional skills to help the shelter online"],
                            ["E", "Deciding to adopt a pet of their own"],
                            ["F", "Struggling with the early weekend start times"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Being surprised by how much cleaning is involved"],
                            ["B", "Gaining confidence in talking to visitors"],
                            ["C", "Having mixed emotions when an animal is adopted"],
                            ["D", "Using professional skills to help the shelter online"],
                            ["E", "Deciding to adopt a pet of their own"],
                            ["F", "Struggling with the early weekend start times"],
                        ],
                        "D",
                        "B2",
                    ),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Map Labelling — Regional Arts Festival",
        """Narrator: Part 4. You will hear an event organiser welcoming visitors to the Regional Arts Festival. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome everyone to the Regional Arts Festival! Let's orient ourselves using your festival map. We are standing at the TICKET GATE at the bottom center.

First, if you'd like to hear live acoustic music in a smaller setting, walk straight north past Fountain Square all the way to the Main Stage at the top of the grounds. Just to the west of the Main Stage, in the north-west corner, is the Acoustic Tent.

Next, for traditional textiles and handmade pottery, head to Craft Alley, the horizontal path running across the middle of the site. On the far eastern side, just north of Craft Alley, you'll find the Ceramics Pavilion.

If you're hungry, walk toward the center of the festival to Fountain Square. Look just north-east of Fountain Square, in the center-east area, and you'll spot the Street Food Market.

For families with young children, head down to the south-west corner of the map. Just north of the Picnic Lawn in that south-west corner is our Kids' Painting Zone.

Finally, if you want to buy festival posters or drop off your coat, look just inside the TICKET GATE on the right-hand side of the main vertical walkway, in the south-center area. That's our Info & Souvenir Booth. Enjoy the festival!""",
        "/static/maps/dtm_map_10.png",
        [
            (
                "map",
                "Label the map of the Regional Arts Festival. Choose the correct letter (A-H) for each area.",
                [
                    (19, "Acoustic Tent", MAP_LETTERS, "A", "B2"),
                    (20, "Ceramics Pavilion", MAP_LETTERS, "E", "B2"),
                    (21, "Street Food Market", MAP_LETTERS, "D", "B2"),
                    (22, "Kids' Painting Zone", MAP_LETTERS, "F", "B2"),
                    (23, "Info & Souvenir Booth", MAP_LETTERS, "G", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Woman: Have you tried that new online language-exchange app?
Man: Yes, I've been using it for about a month to practice my German. You get paired with a native speaker for a thirty-minute video chat—fifteen minutes in their language, fifteen in yours.
Woman: Does it actually help?
Man: Definitely! At first I was terrified of making grammar mistakes, but my partner is super patient, and my speaking speed has improved so much.

Extract 2:
Man: Welcome to Tech Weekly. Today we're reviewing smart thermostats with energy consultant Maya Patel. Maya, do smart thermostats really save households money?
Woman: They can, yes—typically around ten to twelve percent on heating bills. They learn your daily routine and automatically lower the temperature when nobody is home.
Man: Are they complicated to install?
Woman: Most modern ones take less than thirty minutes, though older homes may need an electrician to check the wiring first.

Extract 3:
Woman: Hey Sam, are you joining the company charity run next Sunday?
Man: I'm thinking about it, though I haven't trained much lately. Is it a ten-kilometre race?
Woman: There's a ten-kilometre option, but there's also a five-kilometre fun run that you can walk or jog at your own pace. All entry fees go toward buying books for local primary schools.
Man: Five kilometres sounds much more realistic for me! Sign me up for that one.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "How are sessions structured on the language-exchange app?",
                        abc(
                            "Thirty minutes of grammar quizzes",
                            "Fifteen minutes in each person's language",
                            "One hour of group video lessons",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        25,
                        "What improvement has the man noticed after using the app?",
                        abc(
                            "His writing is more formal",
                            "He speaks German more quickly",
                            "He no longer needs a dictionary",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        26,
                        "How do smart thermostats reduce heating bills?",
                        abc(
                            "By turning down the heat when the house is empty",
                            "By switching automatically to solar power",
                            "By blocking cold air from windows",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        27,
                        "When might a homeowner need an electrician for installation?",
                        abc(
                            "When connecting to Wi-Fi",
                            "In older houses with older wiring",
                            "If they want a twelve percent discount",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        28,
                        "What will the money raised from the charity run buy?",
                        abc(
                            "Sports equipment for teenagers",
                            "Books for local primary schools",
                            "Trees for a city park",
                        ),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "Which distance does Sam decide to enter?",
                        abc("Five kilometres", "Ten kilometres", "Half marathon"),
                        "a",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — Sleep and Memory Consolidation",
        """Narrator: Part 6. You will hear part of a psychology lecture on how sleep affects human memory. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good morning, everyone. Today we're going to explore why getting a full night's sleep is essential for learning—specifically, how sleep helps consolidate our memories.

When you study new vocabulary or attend a lecture during the day, that information is initially stored in a brain region called the hippocampus. Think of the hippocampus as a temporary notebook: it captures facts quickly, but its storage capacity is limited.

During deep sleep, something remarkable happens. Your brain replays the neural patterns from the day's learning and gradually transfers those memories from the hippocampus to the neocortex, which acts as your brain's permanent archive. Scientists call this process memory consolidation.

Different stages of sleep support different kinds of learning. Slow-wave sleep, which dominates the first half of the night, is especially important for remembering facts, dates, and vocabulary. Meanwhile, REM sleep—the stage where most vivid dreaming occurs—helps you master physical skills, such as playing a piano piece or learning a tennis serve.

What happens when students stay awake all night cramming before an exam? Studies show that sleep deprivation reduces the brain's ability to form new memories by nearly forty percent. Even worse, without sleep, the brain cannot clear out metabolic waste products that build up during waking hours.

So, if you want to remember what you study, the smartest strategy isn't drinking more coffee at two a.m.—it's aiming for seven to nine hours of consistent sleep.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "New information is temporarily stored in the ___ during the day.", None, "hippocampus", "C1"),
                    (31, "During deep sleep, memories are transferred to the ___ for long-term storage.", None, "neocortex", "C1"),
                    (32, "Slow-wave sleep mainly strengthens memory for facts and ___.", None, "vocabulary", "B2"),
                    (33, "Learning physical skills is supported by ___ sleep.", None, "REM", "B2"),
                    (34, "Missing sleep can cut the brain's ability to form new memories by ___ percent.", None, "40", "B2"),
                    (35, "Sleep also helps clear away ___ that accumulate while awake.", None, "metabolic waste", "C1"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_11_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Man: Excuse me, is there a pharmacy near here?
Woman: Yes, walk two blocks down this street and turn left at the traffic lights. It's right next to the bakery, and it stays open until nine p.m.
Man: Thank you very much!

Extract 2:
Announcer: Attention library patrons. The main computer room on the first floor will be unavailable tomorrow morning from nine to eleven for a software update. Laptops can still be borrowed at the front desk.

Extract 3:
Woman: How did your job interview go this morning?
Man: Better than I expected! The panel asked some tough questions about my previous project, but they seemed really impressed with my portfolio. They said they'll let me know by Friday.

Extract 4:
Man: Hi, I'd like to return this toaster I bought last week.
Woman: Is there something wrong with it?
Man: Yes, the timer knob broke after only two uses. I have the receipt right here, and I'd prefer a full refund rather than a replacement.

Extract 5:
Woman: Should we take a taxi to the airport tomorrow morning?
Man: A taxi at five a.m. will be expensive. My brother offered to drive us if we buy him breakfast at the terminal café.
Woman: Oh, that's so kind of him! Let's do that.

Extract 6:
Announcer: Welcome to Central Theatre. Before tonight's performance begins, please switch your mobile phones to silent mode. Photography and video recording are strictly prohibited inside the auditorium.

Extract 7:
Man: Why are you moving to a smaller flat? I thought you loved your current place.
Woman: I do, especially the big kitchen, but my landlord just raised the rent by twenty percent. Moving closer to my office will also save me an hour on the train every day.

Extract 8:
Woman: Did you finish painting the spare bedroom?
Man: Almost—I've done two coats on all the walls, but I ran out of white paint before I could finish the ceiling. I'll pick up another tin after work.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "Where is the pharmacy located?",
                        abc("Opposite the traffic lights", "Next to the bakery", "Two blocks behind the station"),
                        "b",
                        "B1",
                    ),
                    (
                        2,
                        "What can library users still do tomorrow morning during the update?",
                        abc("Use the first-floor computers", "Borrow laptops from the front desk", "Print documents in the study hall"),
                        "b",
                        "B1",
                    ),
                    (
                        3,
                        "When will the man hear the result of his job interview?",
                        abc("This afternoon", "Tomorrow morning", "By Friday"),
                        "c",
                        "B1",
                    ),
                    (
                        4,
                        "What does the man want for the broken toaster?",
                        abc("A full refund", "A new replacement", "A free repair"),
                        "a",
                        "B1",
                    ),
                    (
                        5,
                        "How will the speakers get to the airport?",
                        abc("By taxi", "By early train", "With the man's brother"),
                        "c",
                        "B1",
                    ),
                    (
                        6,
                        "What is forbidden inside the theatre auditorium?",
                        abc("Bringing water bottles", "Taking photos and videos", "Entering after the start"),
                        "b",
                        "B1",
                    ),
                    (
                        7,
                        "What is the main reason the woman is moving?",
                        abc("Her kitchen is too small", "Her rent increased significantly", "Her office relocated"),
                        "b",
                        "B2",
                    ),
                    (
                        8,
                        "What still needs to be painted in the spare bedroom?",
                        abc("The ceiling", "The door frame", "One of the walls"),
                        "a",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: City Marathon Volunteer Briefing",
        """Narrator: Part 2. You will hear a race director giving instructions to a volunteer for the upcoming City Marathon. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Woman: Hi, thanks for coming in to collect your volunteer pack for Sunday's City Marathon!
Man: Happy to help. Which station will I be working at?
Woman: You've been assigned to Water Station 3, which is located at the 15-kilometre mark, right outside the City Museum.
Man: Okay, great. What time do I need to be there?
Woman: Runners will pass your station around eight fifteen, so please arrive by seven thirty to help set up the tables and paper cups.
Man: Got it. What should I wear?
Woman: We've put a bright yellow jacket in your pack so runners can spot you easily. Just wear comfortable trainers underneath.
Man: Will there be food or drinks for volunteers?
Woman: Yes, every volunteer gets a packed breakfast with fruit and a sandwich, plus hot coffee from the support van.
Man: That's very thoughtful. Who should I call if we run low on water bottles?
Woman: Call our logistics coordinator, Mrs. Evans—her mobile number is printed on the back of your badge. Also, after the last runner passes at eleven o'clock, please help pack the empty cups into the green recycling bins.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Assigned water station location: ___ kilometres, outside the City Museum.", None, "15", "B1"),
                    (10, "Volunteer arrival time: 7:30 a.m. to set up tables and ___.", None, "cups", "B1"),
                    (11, "Colour of volunteer jacket provided: ___.", None, "yellow", "B1"),
                    (12, "Footwear recommended: comfortable ___.", None, "trainers", "B1"),
                    (13, "Name of logistics coordinator: Mrs. ___.", None, "Evans", "B1"),
                    (14, "Empty cups should be placed in green ___ bins.", None, "recycling", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Living in a Tiny House",
        """Narrator: Part 3. You will hear four different people talking about their experience of living in a tiny house. For questions 15 to 18, choose from the list A to F what each speaker says. There are two extra letters you do not need to use.

Speaker 1:
Woman: Before I moved into my twenty-square-metre tiny house, my wardrobe was bursting with clothes I never wore. Downsizing forced me to donate or sell half of what I owned. Honestly, owning fewer things feels incredibly freeing—I spend ten minutes cleaning on Saturdays instead of three hours.

Speaker 2:
Man: I built my tiny house on a trailer so I could live debt-free, and financially it's been a dream come true. No mortgage, tiny electricity bills, and I managed to pay off my student loans two years ahead of schedule.

Speaker 3:
Woman: I love my little home, but I won't pretend it's always easy when friends visit. There's nowhere to seat six people for dinner, and if my sister stays the weekend, we have to climb over each other's bags. Entertaining guests is definitely the biggest drawback.

Speaker 4:
Man: Living in a tiny space means you quickly learn to use every centimetre wisely. My stairs double as storage drawers, and my dining table folds flat against the wall when I'm not eating. Designing clever multi-purpose furniture has been oddly satisfying.""",
        None,
        [
            (
                "match",
                "Match each speaker (15-18) with the main point they make (A-F). There are two extra letters.",
                [
                    (
                        15,
                        "Speaker 1",
                        [
                            ["A", "Enjoying a simpler life with fewer possessions"],
                            ["B", "Achieving major financial freedom without a mortgage"],
                            ["C", "Finding it awkward to host visitors in a small space"],
                            ["D", "Taking pride in clever space-saving furniture"],
                            ["E", "Missing having a private garden"],
                            ["F", "Struggling to find legal parking for the house"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Enjoying a simpler life with fewer possessions"],
                            ["B", "Achieving major financial freedom without a mortgage"],
                            ["C", "Finding it awkward to host visitors in a small space"],
                            ["D", "Taking pride in clever space-saving furniture"],
                            ["E", "Missing having a private garden"],
                            ["F", "Struggling to find legal parking for the house"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Enjoying a simpler life with fewer possessions"],
                            ["B", "Achieving major financial freedom without a mortgage"],
                            ["C", "Finding it awkward to host visitors in a small space"],
                            ["D", "Taking pride in clever space-saving furniture"],
                            ["E", "Missing having a private garden"],
                            ["F", "Struggling to find legal parking for the house"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Enjoying a simpler life with fewer possessions"],
                            ["B", "Achieving major financial freedom without a mortgage"],
                            ["C", "Finding it awkward to host visitors in a small space"],
                            ["D", "Taking pride in clever space-saving furniture"],
                            ["E", "Missing having a private garden"],
                            ["F", "Struggling to find legal parking for the house"],
                        ],
                        "D",
                        "B2",
                    ),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Map Labelling — Old Town Heritage Quarter",
        """Narrator: Part 4. You will hear a local historian guiding tourists around the Old Town Heritage Quarter. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome to the Old Town Heritage Quarter! Before we stroll through these historic lanes, let's check our map. We are standing at the ARCHWAY GATE at the bottom center.

First, walk straight north past the Central Well to the Historic Mosque at the top of the quarter. Just to the east of the Historic Mosque, in the north-east corner, is the Calligraphy Museum, which houses manuscripts from the fifteenth century.

Next, head down to Bazaar Lane, the horizontal street cutting across the middle of the quarter. On the mid-west side, just north of Bazaar Lane, you'll find the Silk Weaver's Workshop.

For traditional tea and sweets, walk to the far eastern end of Bazaar Lane. On the far eastern side, just north of Bazaar Lane, is the Caravanserai Teahouse.

Now, if you're looking for handmade carpets, head down to the south-west corner of the map. Just north of the Craft Courtyard in that south-west corner is our Carpet Gallery.

Finally, if you need postcards or a guided audio device before leaving, head to the far south-east corner of the quarter. Right there in the south-east corner is the Heritage Bookshop. Enjoy your walk!""",
        "/static/maps/dtm_map_11.png",
        [
            (
                "map",
                "Label the map of Old Town Heritage Quarter. Choose the correct letter (A-H) for each landmark.",
                [
                    (19, "Calligraphy Museum", MAP_LETTERS, "B", "B2"),
                    (20, "Silk Weaver's Workshop", MAP_LETTERS, "C", "B2"),
                    (21, "Caravanserai Teahouse", MAP_LETTERS, "E", "B2"),
                    (22, "Carpet Gallery", MAP_LETTERS, "F", "B2"),
                    (23, "Heritage Bookshop", MAP_LETTERS, "H", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Man: Did you hear that our local cinema is introducing a new ticket subscription?
Woman: No, how does it work?
Man: For twenty dollars a month, you can watch as many standard films as you like, plus you get ten percent off snacks.
Woman: That's great if you go twice a week, though I barely manage one film a month with my kids' schedules, so paying per ticket still makes more sense for me.

Extract 2:
Woman: Today on Nature Watch, we're joined by Dr. Omar Aliyev, who studies migratory birds in Central Asia. Omar, why are wetlands so critical for these birds?
Man: During their thousand-kilometre journeys, birds burn huge amounts of energy. Wetlands act like service stations where they can rest safely and feed on insects and fish before crossing deserts or mountains.
Woman: What's the biggest threat to these wetlands today?
Man: Agricultural irrigation diverting water away from lakes, which shrinks their habitats every decade.

Extract 3:
Man: Hey Lena, how's your presentation for tomorrow's marketing seminar coming along?
Woman: Almost done! I've finished all the slides, but I realised my speech is about twelve minutes long, and we only have eight minutes each.
Man: You'd better cut a few examples so you don't get cut off mid-sentence. Want me to time you while you practice?
Woman: Yes, please! That would be a huge help.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "What does the cinema subscription include?",
                        abc(
                            "Free popcorn on weekends",
                            "Unlimited standard films and a snack discount",
                            "Free VIP seating for two people",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        25,
                        "Why won't the woman buy the subscription?",
                        abc(
                            "She prefers watching films at home",
                            "She doesn't visit the cinema often enough",
                            "She thinks the snack discount is too small",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        26,
                        "How does Dr. Aliyev describe wetlands for migratory birds?",
                        abc(
                            "As places to rest and feed mid-journey",
                            "As permanent winter homes",
                            "As areas where they avoid predators",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        27,
                        "What is the main threat to Central Asian wetlands?",
                        abc(
                            "Urban housing construction",
                            "Water being diverted for farming",
                            "Pollution from nearby factories",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        28,
                        "What problem does Lena have with her presentation?",
                        abc(
                            "Her slides won't load properly",
                            "Her talk is longer than the time limit",
                            "She lost her notes for the seminar",
                        ),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "How does the man offer to help Lena?",
                        abc(
                            "By editing her slides",
                            "By timing her practice run",
                            "By presenting half the talk",
                        ),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — Biomimicry in Modern Engineering",
        """Narrator: Part 6. You will hear part of an engineering lecture on biomimicry—designing technology inspired by nature. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good afternoon, everyone. Today we're exploring biomimicry, an exciting field where engineers solve complex human problems by copying designs that nature has perfected over millions of years.

One famous example comes from Japan's Shinkansen bullet train. In the 1990s, engineers faced a noisy problem: whenever the high-speed train exited a tunnel, it compressed the air in front of it, creating a loud sonic boom that disturbed nearby residents. The lead engineer, who happened to be a keen birdwatcher, looked to the kingfisher for an answer. Kingfishers dive into water at high speed with barely a splash, thanks to their long, narrow beaks. By redesigning the train's nose in the shape of a kingfisher's beak, engineers eliminated the boom and reduced electricity use by fifteen percent.

Another classic case is the lotus leaf. Despite growing in muddy ponds, lotus leaves always stay spotless. Under a microscope, scientists discovered that the leaf surface is covered in tiny bumps coated with a waxy substance. Rainwater rolls off these bumps in spherical drops, picking up dirt particles along the way. Inspired by this self-cleaning effect, manufacturers now produce exterior building paint and glass that wash themselves whenever it rains.

Finally, architects in Zimbabwe studied termite mounds to cool an entire office building in Harare without conventional air conditioning. Termites maintain a steady internal temperature in their mounds by opening and closing air vents at the top and base. Copying this passive ventilation system cut the building's energy consumption by nearly a third.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "Japanese bullet trains originally caused a loud ___ when exiting tunnels.", None, "sonic boom", "B2"),
                    (31, "The train's redesigned nose was inspired by a kingfisher's ___.", None, "beak", "B2"),
                    (32, "The new train nose also cut electricity use by ___ percent.", None, "15", "B2"),
                    (33, "Lotus leaves stay clean because water rolls off tiny ___ bumps.", None, "waxy", "C1"),
                    (34, "This self-cleaning property is now used in exterior ___ and glass.", None, "paint", "B2"),
                    (35, "An office building in Harare used termite-inspired ___ to save energy.", None, "ventilation", "C1"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_12_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Woman: Excuse me, where can I find the children's fiction section?
Man: Go up the stairs to the second floor and turn right. It's just past the graphic novels, near the big windows.
Woman: Lovely, thank you!

Extract 2:
Announcer: Attention shoppers. A blue umbrella was handed in at the customer service desk near the north exit about ten minutes ago. If you believe it belongs to you, please come and describe it to claim it.

Extract 3:
Man: Did you enjoy the outdoor jazz concert last night?
Woman: The band was phenomenal, and the atmosphere was electric! We brought a blanket and sat on the grass. Just wish I'd brought a jacket because it got chilly after nine.

Extract 4:
Woman: Hello, I'd like to schedule an eye test for next week.
Man: Certainly. Dr. Lee has an opening on Tuesday at eleven in the morning, or Thursday at four thirty in the afternoon.
Woman: Tuesday at eleven would be ideal.

Extract 5:
Man: Are we ready to leave for the train station?
Woman: Almost, I'm just checking that I locked the back door and turned off the kitchen lights. Oh, wait—did you grab our printed tickets from the desk?
Man: Yes, they're in my coat pocket.

Extract 6:
Announcer: Dear guests, please note that the hotel gym is open from six a.m. to ten p.m. daily. Complimentary towels and chilled water are available inside the changing rooms.

Extract 7:
Woman: What made you decide to learn photography?
Man: Well, I've always loved hiking in the mountains, and phone photos never captured the colours properly. Buying a second-hand camera last spring really got me hooked.

Extract 8:
Man: Hey Zara, are you still coming to the book club meeting tonight?
Woman: I'm afraid I'll have to skip this month. I've got a massive assignment due tomorrow morning, and I'm only halfway through writing it.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "Where is the children's fiction section?",
                        abc("On the ground floor", "On the second floor near the windows", "Next to the main stairs"),
                        "b",
                        "B1",
                    ),
                    (
                        2,
                        "What was handed in at the customer service desk?",
                        abc("A blue umbrella", "A leather wallet", "A set of keys"),
                        "a",
                        "B1",
                    ),
                    (
                        3,
                        "What did the woman wish she had brought to the concert?",
                        abc("A folding chair", "A warm jacket", "A picnic blanket"),
                        "b",
                        "B1",
                    ),
                    (
                        4,
                        "When will the woman's eye test take place?",
                        abc("Tuesday at 11:00 a.m.", "Tuesday at 4:30 p.m.", "Thursday at 4:30 p.m."),
                        "a",
                        "B1",
                    ),
                    (
                        5,
                        "Where are the printed train tickets?",
                        abc("On the desk", "In the woman's bag", "In the man's coat pocket"),
                        "c",
                        "B1",
                    ),
                    (
                        6,
                        "What is provided free for hotel gym guests?",
                        abc("Personal trainers", "Towels and chilled water", "Sports shoes"),
                        "b",
                        "B1",
                    ),
                    (
                        7,
                        "Why did the man take up photography?",
                        abc("To take better mountain photos", "For a university course", "To start a wedding business"),
                        "a",
                        "B1",
                    ),
                    (
                        8,
                        "Why can't Zara attend book club tonight?",
                        abc("She hasn't finished reading the book", "She has an assignment due tomorrow", "She is feeling unwell"),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Botanical Garden Guided Walk",
        """Narrator: Part 2. You will hear a visitor booking a guided walk at a botanical garden. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Man: Good morning, Greenway Botanical Gardens. How can I help you?
Woman: Hi, I'd like to book two places on this weekend's guided tree walk.
Man: Of course! The walk runs on Saturday morning starting at ten o'clock and lasts about ninety minutes.
Woman: Does the price include entry to the gardens?
Man: Yes, the ticket is 18 dollars per adult, which covers both garden admission and the guided tour. Children under twelve go free.
Woman: Great, it's just two adults. Where does the tour group meet?
Man: Please gather at the Glasshouse entrance, right beside the rose garden. Look for our botanist, Helen, who'll be carrying a green clipboard.
Woman: Got it. Is the path suitable for my mother, who walks with a cane?
Man: Absolutely—the entire route follows flat paved paths, and there are benches every hundred metres if she wants to rest.
Woman: That's reassuring. Is there anything special we should bring?
Man: Just a sun hat, as there isn't much shade along the eastern meadow. And if it rains, we move inside the tropical conservatory.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Duration of the guided walk: ___ minutes.", None, "90", "B1"),
                    (10, "Ticket price per adult: ___ dollars.", None, "18", "B1"),
                    (11, "Meeting point: the ___ entrance.", None, "Glasshouse", "B1"),
                    (12, "Name of the botanist leading the tour: ___.", None, "Helen", "B1"),
                    (13, "Surface of the tour route: flat ___ paths.", None, "paved", "B1"),
                    (14, "Recommended item to bring: a sun ___.", None, "hat", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Taking a Gap Year",
        """Narrator: Part 3. You will hear four different people talking about taking a year off between school and university. For questions 15 to 18, choose from the list A to F what each speaker says. There are two extra letters you do not need to use.

Speaker 1:
Man: At eighteen, I honestly had no idea what subject I wanted to study at university. Everyone else was rushing to apply for engineering or law, so I took a year off to work in a bookshop and think. Having that breathing space stopped me from picking the wrong degree—I eventually chose history and loved every minute.

Speaker 2:
Woman: I spent eight months working at a ski resort in Canada during my gap year. Living thousands of miles from my parents forced me to budget my own rent, cook for myself, and solve problems alone. When I finally started university, I felt way more mature than my classmates.

Speaker 3:
Man: My parents worried I'd forget how to study if I took a year out, but working full-time as an office assistant actually taught me discipline. Managing real deadlines and waking up at seven every morning made university lectures feel easy by comparison.

Speaker 4:
Woman: I spent my gap year volunteering with a marine conservation team in Greece. Seeing scientists collect data on sea turtles inspired me so much that I switched my university application to marine biology as soon as I got home.""",
        None,
        [
            (
                "match",
                "Match each speaker (15-18) with the main point they make (A-F). There are two extra letters.",
                [
                    (
                        15,
                        "Speaker 1",
                        [
                            ["A", "Gaining time to make the right academic choice"],
                            ["B", "Developing personal independence away from home"],
                            ["C", "Learning time-management and work discipline"],
                            ["D", "Discovering a new career passion through volunteering"],
                            ["E", "Saving enough money to pay all tuition fees"],
                            ["F", "Regretting falling behind old school friends"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Gaining time to make the right academic choice"],
                            ["B", "Developing personal independence away from home"],
                            ["C", "Learning time-management and work discipline"],
                            ["D", "Discovering a new career passion through volunteering"],
                            ["E", "Saving enough money to pay all tuition fees"],
                            ["F", "Regretting falling behind old school friends"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Gaining time to make the right academic choice"],
                            ["B", "Developing personal independence away from home"],
                            ["C", "Learning time-management and work discipline"],
                            ["D", "Discovering a new career passion through volunteering"],
                            ["E", "Saving enough money to pay all tuition fees"],
                            ["F", "Regretting falling behind old school friends"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Gaining time to make the right academic choice"],
                            ["B", "Developing personal independence away from home"],
                            ["C", "Learning time-management and work discipline"],
                            ["D", "Discovering a new career passion through volunteering"],
                            ["E", "Saving enough money to pay all tuition fees"],
                            ["F", "Regretting falling behind old school friends"],
                        ],
                        "D",
                        "B2",
                    ),
                ],
            )
        ],
    ),
    (
        4,
        "Part 4: Map Labelling — National Zoo & Safari",
        """Narrator: Part 4. You will hear a zoo guide explaining the layout of the National Zoo & Safari to a group of visitors. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome to the National Zoo & Safari! Before we begin exploring, let's take a quick look at your map. We are standing at the MAIN ENTRANCE at the bottom center.

First, walk straight north to the top of the map where the Bird Aviary is located. Directly west of the Bird Aviary, in the north-west corner, is the Reptile House, which features desert lizards and giant tortoises.

Next, walk back toward the middle of the zoo to the Safari Path that runs horizontally across the map. On the mid-west side, just north of the Safari Path, you'll find the Elephant Enclosure.

Now, look toward the center of the map where the Waterhole is situated. Just north-east of the Waterhole, in the center-east area, is our Giraffe Viewing Deck.

For families needing lunch or shade, head down to the south-west corner of the map. Just north of the Savannah Zone in that south-west corner is the Safari Café.

Finally, before you leave at the end of the day, look just inside the MAIN ENTRANCE on the right-hand side of the main vertical walkway, in the south-center area. That's our Souvenir Shop. Have a fantastic day!""",
        "/static/maps/dtm_map_12.png",
        [
            (
                "map",
                "Label the map of the National Zoo & Safari. Choose the correct letter (A-H) for each attraction.",
                [
                    (19, "Reptile House", MAP_LETTERS, "A", "B2"),
                    (20, "Elephant Enclosure", MAP_LETTERS, "C", "B2"),
                    (21, "Giraffe Viewing Deck", MAP_LETTERS, "D", "B2"),
                    (22, "Safari Café", MAP_LETTERS, "F", "B2"),
                    (23, "Souvenir Shop", MAP_LETTERS, "G", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Woman: Have you tried the new express grocery delivery service?
Man: Yes, I used it twice last week when I was sick. They deliver within thirty minutes from a local warehouse, though the prices are slightly higher than a normal supermarket.
Woman: Is there a delivery fee?
Man: Only two dollars, which is worth it when you're in a hurry or can't leave the house.

Extract 2:
Man: Welcome to History Makers. Today we're talking to archaeologist Dr. Priya Nair about a newly discovered Roman road in northern England. Priya, how did your team locate it?
Woman: We used aerial laser scanning from a small aircraft. Even though the road is buried under farmland, the laser detects tiny bumps in the soil that the human eye can't see from the ground.
Man: And what have you found along the road so far?
Woman: Mostly iron horseshoes and a few bronze coins, which help us date the road to the second century.

Extract 3:
Woman: Hey Tom, are you coming to the photography exhibition opening on Friday?
Man: I'd love to, what time does it start?
Woman: Doors open at six thirty, and the photographer will give a short talk at seven fifteen about her trip across Mongolia.
Man: Sounds fascinating. Do I need to dress formally?
Woman: Not at all—smart casual is fine.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "What is one drawback of the express grocery delivery service?",
                        abc(
                            "Deliveries often arrive late",
                            "Item prices are slightly higher than normal",
                            "The selection of fresh fruit is poor",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        25,
                        "When did the man use the delivery service?",
                        abc(
                            "Before a dinner party",
                            "While he was unwell",
                            "During a snowstorm",
                        ),
                        "b",
                        "B1",
                    ),
                    (
                        26,
                        "How did Dr. Nair's team find the buried Roman road?",
                        abc(
                            "By using aerial laser scanning",
                            "By reading old farm maps",
                            "By digging random test trenches",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        27,
                        "What helped the archaeologists date the road?",
                        abc(
                            "Wooden cart wheels",
                            "Stone mile markers",
                            "Bronze coins",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        28,
                        "What will happen at 7:15 p.m. during the exhibition opening?",
                        abc(
                            "The doors will close",
                            "The photographer will give a talk",
                            "Refreshments will be served",
                        ),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "What does the woman say about the dress code?",
                        abc(
                            "Formal suits are required",
                            "Smart casual is fine",
                            "Traditional clothes are encouraged",
                        ),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — Ocean Microplastics",
        """Narrator: Part 6. You will hear part of a marine science lecture on microplastics in the ocean. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good morning, everyone. Today we're examining one of the most persistent environmental challenges of our time: microplastics in the world's oceans.

By definition, microplastics are tiny plastic fragments measuring less than five millimetres in length—smaller than a grain of rice. They come from two main sources. Primary microplastics are manufactured at that small size, such as the microbeads once added to facial scrubs, or synthetic fibres shed from fleece jackets in washing machines.

Secondary microplastics, on the other hand, are created when larger plastic items—like shopping bags, fishing nets, and drink bottles—break down slowly under sunlight and ocean waves.

Why are microplastics so harmful to marine ecosystems? Because of their tiny size, plankton and small fish mistake them for food. Once ingested, plastic fills their stomachs without providing any nutrients, and toxic chemicals attached to the plastic enter the food chain—eventually reaching larger predators, seabirds, and even humans.

Cleaning up microplastics once they disperse across the open ocean is nearly impossible. Therefore, scientists agree that the most effective solution is stopping plastic from entering waterways in the first place. Installing fine filters in domestic washing machines, for example, can trap up to ninety percent of synthetic clothing fibres before they reach rivers.

Alongside engineering fixes, many countries have banned single-use plastic bags and funded research into biodegradable packaging made from seaweed.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "Microplastics are plastic pieces smaller than ___ millimetres.", None, "5", "B2"),
                    (31, "Washing synthetic clothes releases ___ into wastewater.", None, "fibres", "B2"),
                    (32, "Larger plastic items break down under ocean waves and ___.", None, "sunlight", "B2"),
                    (33, "Plankton and small fish eat microplastics, bringing ___ into the food chain.", None, "toxic chemicals", "C1"),
                    (34, "Filters in washing machines can capture up to ___ percent of clothing fibres.", None, "90", "B2"),
                    (35, "Researchers are developing biodegradable packaging made from ___.", None, "seaweed", "B2"),
                ],
            )
        ],
    ),
]
