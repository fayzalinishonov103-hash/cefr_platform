def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]


MAP_LETTERS = [[c, c] for c in "ABCDEFGH"]


DTM_LISTENING_3_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Man: Excuse me, is this the queue for the ferry to Silver Island?
Woman: No, this line is for the harbour sightseeing cruise. The Silver Island ferry boards from Pier 3, just past the ticket kiosk on your left.
Man: Oh, thanks for letting me know. I'll head over there now.

Extract 2:
Announcer: Attention all passengers at Central Bus Station. Due to roadworks on Oak Avenue, the 10:15 express coach to Oxford will depart from Bay 7 instead of Bay 2. Please check the digital boards for further updates.

Extract 3:
Woman: How did your job interview go this morning?
Man: Well, the manager seemed really impressed with my portfolio, and the office is only ten minutes from my flat. The only snag is that they need someone to start on Monday, and I haven't given notice at my current job yet.

Extract 4:
Man: Good morning, Greenleaf Pharmacy. How can I help?
Woman: Hi, I dropped off a prescription yesterday afternoon and was told it would be ready by midday today. Could I check if it's available for collection?
Man: Let me look. Yes, it's all packed and waiting at the side counter.

Extract 5:
Woman: Are you coming to the photography workshop on Saturday?
Man: I'd love to, especially the session on night portraits, but my sister is moving into her new apartment and asked me to help carry boxes all afternoon.
Woman: That's a shame. Maybe you can join the next one in May.

Extract 6:
Man: What did you think of the new science documentary on Channel 4?
Woman: The underwater footage was breathtaking, though I thought the narrator spoke a bit too quickly during the technical explanations. Overall, I'd still recommend it.

Extract 7:
Woman: Hi Mark, I'm outside the cinema. Where are you?
Man: I'm stuck on the ring road! There's a lorry broken down near the bridge, so traffic isn't moving at all. Go ahead and grab our tickets—I'll be there in about twenty minutes.

Extract 8:
Announcer: Welcome to the City Art Gallery. Please note that flash photography is strictly prohibited in all exhibition rooms. Small bags may be carried inside, while large backpacks must be left at the free cloakroom near the main entrance.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "Where does the man need to go for the Silver Island ferry?",
                        abc("The harbour cruise line", "Pier 3", "The main waiting hall"),
                        "b",
                        "B1",
                    ),
                    (
                        2,
                        "Why has the Oxford coach departure bay changed?",
                        abc("A driver is running late", "There are roadworks on Oak Avenue", "The digital boards are broken"),
                        "b",
                        "B1",
                    ),
                    (
                        3,
                        "What problem does the man mention about the new job?",
                        abc("The office is too far away", "The interviewer disliked his portfolio", "The start date is too soon"),
                        "c",
                        "B2",
                    ),
                    (
                        4,
                        "What does the pharmacist tell the woman?",
                        abc("Her prescription is ready to collect", "She needs to return tomorrow", "A signature is missing from the form"),
                        "a",
                        "B1",
                    ),
                    (
                        5,
                        "Why can't the man attend the photography workshop?",
                        abc("He is helping his sister move", "He is travelling out of town", "The session is already full"),
                        "a",
                        "B1",
                    ),
                    (
                        6,
                        "What criticism does the woman make of the documentary?",
                        abc("The underwater scenes were unclear", "The narrator spoke too fast at times", "The episode was too short"),
                        "b",
                        "B2",
                    ),
                    (
                        7,
                        "Why is Mark late meeting the woman?",
                        abc("He missed his train", "He forgot the cinema address", "Traffic is blocked by a broken-down lorry"),
                        "c",
                        "B1",
                    ),
                    (
                        8,
                        "What must visitors do with large backpacks?",
                        abc("Carry them in front of their body", "Leave them at the free cloakroom", "Keep them outside the building"),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Evening Language Course Enquiry",
        """Narrator: Part 2. You will hear a woman calling a language centre to ask about an evening Italian course. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Man: Good afternoon, Horizon Language Centre. Liam speaking.
Woman: Hi Liam. I'm interested in joining your evening Italian course for beginners this autumn. Could you give me a few details?
Man: Certainly! Our next beginner group starts on Wednesday the fourteenth of September.
Woman: Great. And what time do the classes run?
Man: Every Wednesday from half past six until eight-thirty in the evening. Each course lasts for ten weeks.
Woman: Ten weeks sounds manageable. How much is the tuition fee?
Man: The full fee is 180 pounds, which includes your coursebook and access to our online audio practice portal.
Woman: That's very reasonable. Do I need to bring anything special to the first lesson?
Man: Just a notebook and a pen. Everything else is provided. Also, our classrooms are on the third floor of the North Building, right next to the lift.
Woman: Perfect. And is there a maximum number of students per class?
Man: Yes, we cap every group at twelve students so everyone gets plenty of speaking practice.
Woman: That's great to hear. How do I reserve my place?
Man: Just fill out the registration form on our website and pay a small deposit by Friday. My surname is Carter if you need any help—C-A-R-T-E-R.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Day of weekly classes: ___.", None, "Wednesday", "B1"),
                    (10, "Length of the course: ___ weeks.", None, "10", "B1"),
                    (11, "Total course fee: ___ pounds.", None, "180", "B1"),
                    (12, "Location of classrooms: the ___ floor of the North Building.", None, "third", "B1"),
                    (13, "Maximum class size: ___ students.", None, "12", "B1"),
                    (14, "Contact person's surname: ___.", None, "Carter", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Learning a Musical Instrument as an Adult",
        """Narrator: Part 3. You will hear four adults talking about learning to play a musical instrument later in life. For questions 15 to 18, choose from the list A to F what each speaker says about their experience. There are two extra letters you do not need to use.

Speaker 1:
Woman: I started taking piano lessons at thirty-five, mostly because I wanted a screen-free hobby after work. To be honest, the hardest part wasn't reading music—it was finding thirty quiet minutes every day to practise without feeling guilty about household chores waiting for me. Once I scheduled practice into my calendar like an appointment, things clicked.

Speaker 2:
Man: When I bought a second-hand guitar last year, I assumed I'd be strumming my favourite songs within a month. Instead, my fingertips hurt for weeks and my chord changes sounded clumsy. Having a patient teacher who broke each piece into tiny sections kept me from giving up during that frustrating first stage.

Speaker 3:
Woman: I joined a community cello group six months ago, and the biggest surprise has been the friendships I've made. Practicing alone in my living room used to feel repetitive, whereas rehearsing with ten other beginners every Tuesday night gives me something lively to look forward to all week.

Speaker 4:
Man: For me, picking up the saxophone has completely changed how I listen to music. Before, a jazz track was just pleasant background noise while cooking. Now I catch myself analysing the rhythm, the phrasing, and how the players breathe between notes—it's like discovering a hidden layer in songs I've heard for decades.""",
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
                            ["A", "Struggling to fit regular practice into a busy routine"],
                            ["B", "Needing a supportive instructor to get past early difficulties"],
                            ["C", "Enjoying the social side of playing in a group"],
                            ["D", "Appreciating familiar music in a deeper way"],
                            ["E", "Spending too much money on equipment"],
                            ["F", "Performing nervously in front of a large audience"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Struggling to fit regular practice into a busy routine"],
                            ["B", "Needing a supportive instructor to get past early difficulties"],
                            ["C", "Enjoying the social side of playing in a group"],
                            ["D", "Appreciating familiar music in a deeper way"],
                            ["E", "Spending too much money on equipment"],
                            ["F", "Performing nervously in front of a large audience"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Struggling to fit regular practice into a busy routine"],
                            ["B", "Needing a supportive instructor to get past early difficulties"],
                            ["C", "Enjoying the social side of playing in a group"],
                            ["D", "Appreciating familiar music in a deeper way"],
                            ["E", "Spending too much money on equipment"],
                            ["F", "Performing nervously in front of a large audience"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Struggling to fit regular practice into a busy routine"],
                            ["B", "Needing a supportive instructor to get past early difficulties"],
                            ["C", "Enjoying the social side of playing in a group"],
                            ["D", "Appreciating familiar music in a deeper way"],
                            ["E", "Spending too much money on equipment"],
                            ["F", "Performing nervously in front of a large audience"],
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
        "Part 4: Map Labelling — Riverside Cultural Centre",
        """Narrator: Part 4. You will hear a coordinator giving a tour overview of the Riverside Cultural Centre. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome to the Riverside Cultural Centre! Let's look at your site map so you can find everything easily today. We're starting at the MAIN GATE at the bottom centre of the map.

First, if you need a coffee or a light lunch, walk straight up from the MAIN GATE toward the central Courtyard, then turn right along River Walk. On the far eastern side, just north of River Walk, you'll see our Riverside Café with terrace seating.

Next, for anyone attending the afternoon poetry reading, head west along River Walk past the Courtyard. Just north of River Walk on the mid-west side is the Studio Theatre, where all spoken-word and small drama events take place.

If you're interested in local crafts, walk to the far north-west corner of the grounds, just to the west of the Sculpture Garden at the top centre. That building in the north-west corner is our Pottery Workshop, where artists demonstrate traditional glazing techniques.

Now, if you'd like to browse our art books and postcards, go back down toward the MAIN GATE. Just to the east of the main vertical walkway near the entrance is the Bookshop, right across from the Reception Hall on the bottom-left.

Finally, for visitors who brought young children, head to the south-west corner just north of the Reception Hall. There you'll find the Children's Craft Zone, a bright outdoor pavilion with shaded tables. Enjoy your visit!""",
        "/static/maps/dtm_map_3.png",
        [
            (
                "map",
                "Label the map of Riverside Cultural Centre. Choose the correct letter (A-H) for each location.",
                [
                    (19, "Riverside Café", MAP_LETTERS, "E", "B2"),
                    (20, "Studio Theatre", MAP_LETTERS, "C", "B2"),
                    (21, "Pottery Workshop", MAP_LETTERS, "A", "B2"),
                    (22, "Bookshop", MAP_LETTERS, "G", "B2"),
                    (23, "Children's Craft Zone", MAP_LETTERS, "F", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Woman: Have you tried the new bike-sharing scheme near the university?
Man: Yes, I used it twice this week. Unlocking a bike with the app takes seconds, and the docking stations are right outside the library.
Woman: Is it expensive?
Man: Not at all—the first thirty minutes of any trip are free if you have a student pass. The only annoying thing is that by nine in the morning, the racks outside the science building are completely full, so I have to ride two blocks further to return the bike.

Extract 2:
Man: Today on Design Matters, I'm talking to architect Hannah Brooks about converting old warehouses into apartments. Hannah, what's the biggest challenge?
Woman: People always think it's structural repairs, but usually the brickwork is rock solid. The real headache is insulation and natural light. Old industrial buildings have huge windows on one side and none on the other, so keeping winter heating bills down without making the rooms dark takes clever planning.
Man: Yet buyers still love them.
Woman: Oh, definitely—high ceilings and exposed beams give a sense of space you rarely get in modern flats.

Extract 3:
Woman: Did you hear the local library is launching a Tool Lending Library next month?
Man: A tool library? You mean drills and saws instead of novels?
Woman: Exactly! Residents can borrow everything from hedge trimmers to sewing machines for up to a week. You just need to attend a short ten-minute safety briefing the first time you borrow power tools.
Man: That's brilliant. I've been putting off fixing my garden fence because I didn't want to buy an expensive electric drill for one afternoon's work.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "How long can students ride a shared bike for free?",
                        abc("15 minutes", "30 minutes", "60 minutes"),
                        "b",
                        "B1",
                    ),
                    (
                        25,
                        "What problem does the man have with the bike-sharing scheme?",
                        abc(
                            "The app crashes frequently",
                            "Docking racks near his building are full at 9:00 a.m.",
                            "The bikes are poorly maintained",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        26,
                        "According to Hannah Brooks, what is the main difficulty when converting warehouses?",
                        abc(
                            "Repairing weak brick walls",
                            "Balancing insulation and natural light",
                            "Getting planning permission from the city",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "Why do buyers still find converted warehouses attractive?",
                        abc(
                            "They offer high ceilings and a spacious feel",
                            "They are cheaper than modern flats",
                            "They always include private gardens",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        28,
                        "What must residents do before borrowing power tools from the new library?",
                        abc(
                            "Pay a refundable cash deposit",
                            "Complete a brief safety briefing",
                            "Show proof of home ownership",
                        ),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "Why is the man excited about the tool library?",
                        abc(
                            "He wants to borrow a sewing machine",
                            "He needs a drill to repair his garden fence",
                            "He plans to donate his old tools",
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
        "Part 6: Academic Lecture — Urban Heat Islands",
        """Narrator: Part 6. You will hear part of an environmental science lecture on the urban heat island effect. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Welcome to today's lecture on urban microclimates. Have you ever noticed that a city centre feels noticeably warmer on a summer evening than the surrounding countryside? This phenomenon is known as the urban heat island effect.

In large metropolitan areas, daytime temperatures can be up to four degrees higher than in nearby rural zones, and the difference is often even greater after sunset. Why does this happen?

The primary culprit is dark surfaces such as asphalt roads and tar roofs. Unlike grass or soil, which reflect a fair amount of sunlight, dark materials absorb solar radiation all day and release it slowly as heat throughout the night.

Another major factor is the lack of vegetation. Trees and plants naturally cool the air through a process called transpiration, where moisture evaporates from leaves. When cities replace parks with concrete, they lose this built-in cooling system.

Additionally, human activities generate waste heat directly. Air conditioning units, vehicle engines, and industrial machinery all pump warm air into narrow streets, where tall buildings can block cooling breezes.

Fortunately, urban planners have effective solutions. Painting rooftops with reflective white coatings—often called cool roofs—can lower building surface temperatures dramatically. Expanding street-tree canopies and creating pocket parks also helps bring temperatures back down.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "Cities can be up to ___ degrees warmer than nearby rural areas.", None, "4", "B2"),
                    (31, "Dark surfaces like ___ roads absorb solar radiation during the day.", None, "asphalt", "B2"),
                    (32, "Plants cool the air naturally through a process called ___.", None, "transpiration", "C1"),
                    (33, "Replacing parks with ___ removes a city's natural cooling system.", None, "concrete", "B2"),
                    (34, "Tall buildings can block cooling ___ in narrow streets.", None, "breezes", "B2"),
                    (35, "Reflective white coatings on buildings are known as ___.", None, "cool roofs", "C1"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_4_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Woman: Excuse me, I left my umbrella on the train that arrived from Leeds ten minutes ago. Where can I report it?
Man: You'll need to go to the Lost Property office at the far end of Platform 1, right beside the newsagent. They hold items found on incoming trains for thirty days.
Woman: Thank you, I'll walk over there right now.

Extract 2:
Announcer: Welcome to Oakfield Shopping Centre. Our multi-storey car park will close early tonight at 9:00 p.m. for electrical maintenance. Customers staying for the late cinema screening are advised to move their vehicles to the open-air West Car Park before nine.

Extract 3:
Man: Did you enjoy the cooking class last night?
Woman: It was fun, though much faster-paced than I expected! The chef demonstrated four dishes in two hours, so I barely had time to write down the spice measurements. Still, the Thai curry we made tasted fantastic.

Extract 4:
Woman: Hello, Westside Dental Clinic.
Man: Hi, I'm calling for Mrs. Patel. She has a check-up booked for Tuesday morning, but she's caught a bad cold and would like to move it to next week.
Woman: No problem at all. Let's put her down for next Wednesday at eleven.

Extract 5:
Man: Have you decided which laptop to buy for university?
Woman: I was looking at the silver ultra-thin model, which is super light to carry, but it only has one USB port and costs two hundred pounds more. I'm going with the slightly heavier black one—it's better value and has a longer battery life.

Extract 6:
Woman: Are we still meeting at the botanical gardens at two?
Man: Actually, the forecast says heavy thunderstorms from one o'clock onwards. How about we visit the Natural History Museum instead? It's free entry and completely indoors.
Woman: Good idea! Let's meet by the museum steps at two.

Extract 7:
Announcer: Attention library visitors. Quiet study rooms on the second floor are fully booked for the rest of the afternoon. Additional silent desks are available in the Basement Reading Annex, which can be reached via the central staircase.

Extract 8:
Man: Hey, did you get a chance to read my draft report?
Woman: Yes, I sent you comments by email an hour ago. The data analysis section is really strong, though I think the conclusion needs a clearer summary of your main recommendations.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "Where should the woman go to ask about her lost umbrella?",
                        abc("The ticket counter", "The end of Platform 1", "The train guard's office"),
                        "b",
                        "B1",
                    ),
                    (
                        2,
                        "Why are cinema customers asked to move their cars?",
                        abc(
                            "The West Car Park is cheaper",
                            "The multi-storey car park is closing early for maintenance",
                            "A street market is blocking the exit",
                        ),
                        "b",
                        "B1",
                    ),
                    (
                        3,
                        "What did the woman find challenging about the cooking class?",
                        abc("The ingredients were hard to find", "The pace of the class was too fast", "The curry was too spicy"),
                        "b",
                        "B2",
                    ),
                    (
                        4,
                        "Why is Mrs. Patel's appointment being moved?",
                        abc("She is travelling abroad", "She has a bad cold", "The dentist is unavailable"),
                        "b",
                        "B1",
                    ),
                    (
                        5,
                        "Why does the woman choose the black laptop?",
                        abc("It is lighter to carry", "It has better value and battery life", "It comes in her favourite colour"),
                        "b",
                        "B1",
                    ),
                    (
                        6,
                        "Why do the speakers change their meeting place?",
                        abc("The gardens are closed for repairs", "Thunderstorms are forecast", "The museum has a special discount"),
                        "b",
                        "B1",
                    ),
                    (
                        7,
                        "Where can visitors find extra silent study desks?",
                        abc("On the second floor", "In the Basement Reading Annex", "Outside the central staircase"),
                        "b",
                        "B1",
                    ),
                    (
                        8,
                        "What does the woman suggest improving in the man's report?",
                        abc("The data analysis section", "The title page", "The conclusion summary"),
                        "c",
                        "B2",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Weekend Volunteer Clean-Up",
        """Narrator: Part 2. You will hear a coordinator briefing a new volunteer about a weekend river clean-up event. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Woman: Hi there! Thanks for signing up for our Riverbank Clean-Up this Saturday. Have you volunteered with us before?
Man: No, this is my first time. Could you tell me where and when we're meeting?
Woman: Of course. Everyone meets at 9:00 a.m. at the Wooden Bridge near North Park. Please try to arrive ten minutes early so we can hand out equipment.
Man: Got it. What should I wear?
Woman: Definitely wear sturdy waterproof boots, because the paths near the water can get muddy. We'll provide thick gardening gloves and litter pickers.
Man: Great. How long does the clean-up usually last?
Woman: We work for about three hours, finishing at noon. Afterwards, a local bakery donates free sandwiches and hot drinks for all volunteers.
Man: That's very kind of them! How many volunteers are expected this Saturday?
Woman: We have 25 people registered so far, which is a fantastic turnout. We'll split into small teams of five, each led by an experienced team captain.
Man: Do I need to bring my own rubbish bags?
Woman: No, we supply heavy-duty bags—blue ones for plastic recycling and black ones for general waste.
Man: Perfect. Who should I call if I get lost on the way?
Woman: You can ring my mobile, or ask for Hannah at the park café. See you on Saturday!""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Meeting point: the Wooden ___ near North Park.", None, "Bridge", "B1"),
                    (10, "Recommended footwear: waterproof ___.", None, "boots", "B1"),
                    (11, "Duration of the clean-up: ___ hours.", None, "3", "B1"),
                    (12, "Total number of registered volunteers: ___.", None, "25", "B1"),
                    (13, "Bag colour used for plastic recycling: ___.", None, "blue", "B1"),
                    (14, "Name of the coordinator to ask for: ___.", None, "Hannah", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Switching to a Paperless Office",
        """Narrator: Part 3. You will hear four employees talking about their company's recent move to a paperless office. For questions 15 to 18, choose from the list A to F what each speaker says about the change. There are two extra letters you do not need to use.

Speaker 1:
Man: At first, I hated the idea of giving up printed folders. I'd had the same filing cabinet beside my desk for twelve years! Now, though, finding an invoice from 2021 takes three seconds with a keyword search instead of twenty minutes of flipping through dusty binders.

Speaker 2:
Woman: Our team works across three different cities, and going digital has transformed how we collaborate. Previously, someone had to scan signed contracts and email bulky attachments back and forth. Now everyone edits the same cloud document in real time without version mix-ups.

Speaker 3:
Man: Don't get me wrong—saving trees is great—but staring at PDFs on a monitor for eight hours straight gives me terrible eye strain. When I used to proofread long reports on paper, I spotted typos much more easily than I do on a glowing screen.

Speaker 4:
Woman: The funniest benefit for me is how tidy our office looks now. We cleared out six massive storage shelves of old paper files and turned that corner into a bright lounge area with plants and comfortable sofas. The whole floor feels calmer and more spacious.""",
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
                            ["A", "Locating old documents is much faster"],
                            ["B", "Remote teamwork on shared files is smoother"],
                            ["C", "Reading on screens causes tired eyes and missed errors"],
                            ["D", "Removing paper storage freed up pleasant office space"],
                            ["E", "Software training took too much time"],
                            ["F", "Printing costs dropped only slightly"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Locating old documents is much faster"],
                            ["B", "Remote teamwork on shared files is smoother"],
                            ["C", "Reading on screens causes tired eyes and missed errors"],
                            ["D", "Removing paper storage freed up pleasant office space"],
                            ["E", "Software training took too much time"],
                            ["F", "Printing costs dropped only slightly"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Locating old documents is much faster"],
                            ["B", "Remote teamwork on shared files is smoother"],
                            ["C", "Reading on screens causes tired eyes and missed errors"],
                            ["D", "Removing paper storage freed up pleasant office space"],
                            ["E", "Software training took too much time"],
                            ["F", "Printing costs dropped only slightly"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Locating old documents is much faster"],
                            ["B", "Remote teamwork on shared files is smoother"],
                            ["C", "Reading on screens causes tired eyes and missed errors"],
                            ["D", "Removing paper storage freed up pleasant office space"],
                            ["E", "Software training took too much time"],
                            ["F", "Printing costs dropped only slightly"],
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
        "Part 4: Map Labelling — Westfield Sports Complex",
        """Narrator: Part 4. You will hear a sports centre manager explaining the layout of the Westfield Sports Complex. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Good morning, athletes and spectators, and welcome to the Westfield Sports Complex! Let's orient ourselves on the map before today's events begin. We're standing right at the SOUTH ENTRANCE at the bottom centre.

First, if you need to pick up your race number or check in, head straight north toward the central Scoreboard, and look just north-east of the Scoreboard. That's where the Registration Desk is set up, right in the centre-east area.

Next, for swimmers competing in the morning heats, continue north past the Scoreboard toward the Training Pitch at the top centre. Directly to the east of the Training Pitch, in the north-east corner of the complex, is our Olympic Swimming Pool.

Now, if you're looking for the Fitness Gym, walk west along Track Path from the Scoreboard. Just north of Track Path on the mid-west side is the Fitness Gym, which has glass walls overlooking the Track Path.

For spectators who need medical assistance or ice packs, walk to the far south-east corner of the grounds, east of the SOUTH ENTRANCE. That's where our First Aid Station is located, with easy ambulance access.

Finally, if you'd like to grab a protein smoothie or a hot meal, walk past the Main Arena in the bottom-left and head north-west to the far north-west corner, to the left of the Training Pitch. That's our Athletes' Diner. Best of luck to everyone competing today!""",
        "/static/maps/dtm_map_4.png",
        [
            (
                "map",
                "Label the map of Westfield Sports Complex. Choose the correct letter (A-H) for each facility.",
                [
                    (19, "Registration Desk", MAP_LETTERS, "D", "B2"),
                    (20, "Olympic Swimming Pool", MAP_LETTERS, "B", "B2"),
                    (21, "Fitness Gym", MAP_LETTERS, "C", "B2"),
                    (22, "First Aid Station", MAP_LETTERS, "H", "B2"),
                    (23, "Athletes' Diner", MAP_LETTERS, "A", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Man: You look exhausted, Maya. Have you been working late again?
Woman: Not really—it's my new puppy! He wakes up at five every morning wanting to play, and he chewed through my charger cable yesterday.
Man: Oh no! Are you taking him to obedience classes?
Woman: Yes, we start next Saturday. The trainer told me the secret is short, five-minute practice sessions three times a day rather than one long session when the dog gets bored.

Extract 2:
Woman: Welcome to Tech Focus. Today we're reviewing smart thermostats with energy specialist Dan Ellis. Dan, do they actually save households money?
Man: They can cut heating bills by around ten to fifteen percent, mainly because they learn when you leave the house and turn the heating down automatically. However, if someone works from home all day, the savings are much smaller.
Woman: Are they difficult to install?
Man: Most modern boilers connect easily, though older heating systems sometimes require a qualified electrician to wire them safely.

Extract 3:
Man: Did you book the tickets for the jazz festival in July?
Woman: Not yet—I noticed the weekend pass jumped by twenty pounds since last month.
Man: Really? Why did it go up?
Woman: Apparently the early-bird discount ended on Sunday. Still, if we buy four tickets together under the group offer, we get fifteen percent off the standard price. Let's ask Sam and Priya if they want to join us tonight.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "Why is Maya tired?",
                        abc("She has been working overtime", "Her new puppy wakes her up very early", "She stayed up late studying"),
                        "b",
                        "B1",
                    ),
                    (
                        25,
                        "What advice did the dog trainer give Maya?",
                        abc("Walk the puppy for an hour each morning", "Use short training sessions several times a day", "Wait until the puppy is older"),
                        "b",
                        "B2",
                    ),
                    (
                        26,
                        "When do smart thermostats save the least money, according to Dan?",
                        abc("In very large houses", "When someone stays at home all day", "During mild autumn weather"),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "What may be needed when installing a smart thermostat in an older home?",
                        abc("A brand-new boiler", "A qualified electrician", "Faster home broadband"),
                        "b",
                        "B2",
                    ),
                    (
                        28,
                        "Why did the festival ticket price increase?",
                        abc("The main band added an extra show", "The early-bird discount expired", "Weekend passes are nearly sold out"),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "How does the woman suggest saving money on the tickets?",
                        abc("Waiting until the day of the festival", "Buying a single-day pass instead", "Using a four-person group discount"),
                        "c",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — Deep-Sea Bioluminescence",
        """Narrator: Part 6. You will hear part of a marine biology lecture on bioluminescence in the deep ocean. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good morning. Today we're diving into one of the ocean's most dazzling phenomena: bioluminescence—the ability of living organisms to produce their own light.

Below a depth of roughly two hundred metres, sunlight fades almost completely into what scientists call the twilight zone. Yet this dark world is far from lifeless. Researchers estimate that more than seventy-five percent of deep-sea creatures can generate light.

Chemically, this light is produced when a molecule called luciferin reacts with oxygen, assisted by an enzyme. Unlike a traditional light bulb, which wastes most of its energy as heat, bioluminescence is remarkably efficient—almost all the energy becomes pure cold light, usually in shades of blue or green because those wavelengths travel furthest through seawater.

Why do sea creatures glow? First, for hunting. The deep-sea anglerfish dangles a glowing lure in front of its mouth to attract curious prey right into its jaws.

Second, for defence. Certain small squid release a cloud of glowing mucus when threatened, startling predators long enough for the squid to dart away. Other fish use light on their bellies to match the faint sunlight above, a camouflage trick called counter-illumination.

Finally, some species use specific flash patterns to recognise mates in the pitch-black water.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "Sunlight fades below about ___ metres in the twilight zone.", None, "200", "B2"),
                    (31, "Over 75% of ___ creatures can produce their own light.", None, "deep-sea", "B2"),
                    (32, "Light is created when ___ reacts with oxygen.", None, "luciferin", "C1"),
                    (33, "Bioluminescent light is mostly ___ or green in colour.", None, "blue", "B2"),
                    (34, "Some squid release glowing ___ to confuse predators.", None, "mucus", "C1"),
                    (35, "Belly lights used as camouflage are called ___.", None, "counter-illumination", "C1"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_5_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Man: Excuse me, does the museum audio guide come in Spanish?
Woman: Yes, we have Spanish, French, German, and Japanese. You can pick up a headset at the desk just inside the main hall—it's included in your admission ticket.
Man: Oh, wonderful! I thought there was an extra charge.

Extract 2:
Announcer: Attention shoppers in the Grand Market. A silver keyring with a small blue luggage tag has been handed in at the Customer Service Desk on the ground floor. If you think it belongs to you, please come to collect it with proof of identity.

Extract 3:
Woman: How was the jazz concert in the park last night?
Man: The musicians were incredible, especially the trumpeter! Unfortunately, the sound system cut out twice during the second half, and we were sitting so far back we could barely hear the announcements.

Extract 4:
Man: Hi Claire, are we still on for tennis at five?
Woman: Sorry, Tom, I'm still stuck at the office finishing a client presentation. Could we push it back to six-thirty? The courts stay lit until nine.
Man: Six-thirty works for me—see you then!

Extract 5:
Woman: I'm thinking of ordering that wooden bookshelf online, but the delivery fee is twenty-five pounds.
Man: Wait—isn't there a branch of that furniture store near the retail park? If you click 'collect in store', delivery is completely free and it's ready in two hours.
Woman: Good catch! I'll drive over after lunch.

Extract 6:
Man: Did you finish watching that mystery series everyone's talking about?
Woman: I watched the first three episodes, and the acting is top-notch, but the plot twists felt a bit predictable. I don't think I'll bother with the second season.

Extract 7:
Announcer: Passengers on the 14:20 ferry to Harbour Island, please note that boarding will begin in ten minutes. Kindly have your digital boarding passes ready on your phone screen to keep the queue moving smoothly.

Extract 8:
Woman: Excuse me, is this seat taken?
Man: No, go ahead—my friend just went to buy a coffee, and he's sitting across the aisle. Oh, mind the wet umbrella on the floor there!""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "How much does the museum audio guide cost?",
                        abc("It is free with the entry ticket", "It costs an extra five pounds", "Only Spanish guides are free"),
                        "a",
                        "B1",
                    ),
                    (
                        2,
                        "What item was found in the Grand Market?",
                        abc("A blue suitcase", "A silver keyring with a blue tag", "A leather wallet"),
                        "b",
                        "B1",
                    ),
                    (
                        3,
                        "What spoilt the jazz concert slightly for the man?",
                        abc("The musicians arrived late", "The sound system failed twice", "It started raining halfway through"),
                        "b",
                        "B2",
                    ),
                    (
                        4,
                        "What time will Tom and Claire play tennis?",
                        abc("5:00 p.m.", "6:30 p.m.", "9:00 p.m."),
                        "b",
                        "B1",
                    ),
                    (
                        5,
                        "How does the woman decide to get the bookshelf?",
                        abc("Pay for home delivery", "Collect it from the local branch", "Wait for a seasonal sale"),
                        "b",
                        "B1",
                    ),
                    (
                        6,
                        "Why won't the woman watch the second season of the series?",
                        abc("She disliked the actors", "The episodes were too long", "The plot felt predictable"),
                        "c",
                        "B2",
                    ),
                    (
                        7,
                        "What are ferry passengers asked to have ready?",
                        abc("Their passports", "Digital boarding passes on their phones", "Printed paper tickets"),
                        "b",
                        "B1",
                    ),
                    (
                        8,
                        "What does the man warn the woman about?",
                        abc("A wet umbrella on the floor", "A broken seat", "His friend's luggage"),
                        "a",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Pottery Studio Membership",
        """Narrator: Part 2. You will hear a man enquiring about joining a community pottery studio. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Woman: Hello, Clayworks Studio! How can I help you today?
Man: Hi, I'm interested in signing up for your open-studio membership. Could you explain how it works?
Woman: Sure! Once you've completed a beginner induction, you can use our wheels and worktables whenever the studio is open.
Man: Great. What are the opening hours?
Woman: We're open Tuesday through Sunday from ten in the morning until nine at night. We're closed every Monday for kiln maintenance and deep cleaning.
Man: Okay, good to know. How much is the monthly membership?
Woman: It's 65 pounds per month, which includes unlimited use of tools, aprons, and glazes. You only pay extra for the clay itself, which we sell in ten-kilogram bags.
Man: That sounds very fair. Is there a place to store unfinished pots between visits?
Woman: Yes! Every member gets a personal shelf in the drying room, labelled with their name.
Man: And how long does it take for a piece to be fired in the kiln?
Woman: Usually about five days from the time you place it on the firing trolley. We send you a text message as soon as it's ready to collect.
Man: Brilliant. Where exactly is the studio located?
Woman: We're at 18 Foundry Lane, right behind the old clocktower. Come by any afternoon for a quick tour!""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Day the studio is closed for maintenance: ___.", None, "Monday", "B1"),
                    (10, "Monthly membership fee: ___ pounds.", None, "65", "B1"),
                    (11, "Clay is sold in bags weighing ___ kilograms.", None, "10", "B1"),
                    (12, "Unfinished items are kept on a personal shelf in the ___ room.", None, "drying", "B1"),
                    (13, "Typical waiting time for kiln firing: ___ days.", None, "5", "B1"),
                    (14, "Studio street address: 18 ___ Lane.", None, "Foundry", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Living Without a Car",
        """Narrator: Part 3. You will hear four people talking about their decision to sell their car and rely on other forms of transport. For questions 15 to 18, choose from the list A to F what each speaker says was the biggest impact of the change. There are two extra letters you do not need to use.

Speaker 1:
Woman: Honestly, the shock came when I checked my bank account after six months. Between insurance, road tax, servicing, and petrol, that old hatchback had been swallowing nearly four hundred pounds a month! Even with occasional taxi rides, I'm saving enough to pay for a proper holiday every year.

Speaker 2:
Man: I didn't expect how much fitter I'd feel. Because I now walk twenty minutes to the train station and cycle to the shops, I'm easily hitting ten thousand steps a day without ever stepping foot in a gym. My knees feel better and I sleep much more soundly.

Speaker 3:
Woman: The hardest adjustment for me has been spontaneous weekend trips. When you want to visit a quiet coastal village on a Sunday, buses only run every two hours, so you have to plan every connection carefully instead of just tossing a bag in the boot and driving off.

Speaker 4:
Man: Strangely enough, I feel much more connected to my neighbourhood now. When you drive everywhere, you just zoom past people behind glass. Walking to the local bakery and chatting with neighbours at the bus stop has made me feel genuinely part of the community.""",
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
                            ["A", "Saving a surprising amount of money each month"],
                            ["B", "Improving physical fitness through daily walking and cycling"],
                            ["C", "Finding weekend travel less spontaneous and convenient"],
                            ["D", "Feeling more involved in the local neighbourhood"],
                            ["E", "Having trouble carrying heavy groceries home"],
                            ["F", "Missing the comfort of listening to podcasts while driving"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Saving a surprising amount of money each month"],
                            ["B", "Improving physical fitness through daily walking and cycling"],
                            ["C", "Finding weekend travel less spontaneous and convenient"],
                            ["D", "Feeling more involved in the local neighbourhood"],
                            ["E", "Having trouble carrying heavy groceries home"],
                            ["F", "Missing the comfort of listening to podcasts while driving"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Saving a surprising amount of money each month"],
                            ["B", "Improving physical fitness through daily walking and cycling"],
                            ["C", "Finding weekend travel less spontaneous and convenient"],
                            ["D", "Feeling more involved in the local neighbourhood"],
                            ["E", "Having trouble carrying heavy groceries home"],
                            ["F", "Missing the comfort of listening to podcasts while driving"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Saving a surprising amount of money each month"],
                            ["B", "Improving physical fitness through daily walking and cycling"],
                            ["C", "Finding weekend travel less spontaneous and convenient"],
                            ["D", "Feeling more involved in the local neighbourhood"],
                            ["E", "Having trouble carrying heavy groceries home"],
                            ["F", "Missing the comfort of listening to podcasts while driving"],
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
        "Part 4: Map Labelling — Botanical Gardens",
        """Narrator: Part 4. You will hear a head gardener introducing the layout of the Botanical Gardens. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome to the Botanical Gardens! Before you explore our collections, let's check five highlights on your map. We are standing at the VISITOR GATE at the bottom centre.

First, if you'd like to see our colourful butterflies, walk north from the VISITOR GATE to the Lily Pond in the centre, then turn right along Palm Avenue. At the far eastern end, just north of Palm Avenue, is the Butterfly Pavilion.

Next, for anyone interested in medicinal plants, head back toward the Lily Pond and look just north-east of it. Right there in the centre-east area is our Herb Garden, which smells wonderful in the afternoon sun.

If you're travelling with children or want a quiet place to eat lunch, walk west from the VISITOR GATE past the Glass Conservatory on the bottom-left. Directly north of the Glass Conservatory in the south-west corner is the Shaded Picnic Lawn.

Now, for our rare desert cacti, walk all the way north past the Lily Pond to the Rose Terrace at the top centre. Just to the west of the Rose Terrace, in the north-west corner, you'll find the Cactus House.

Finally, if you want to buy seeds or gardening books on your way out, look just to the east of the main vertical walkway near the VISITOR GATE. That small timber building in the south-centre is our Garden Shop. Have a lovely day!""",
        "/static/maps/dtm_map_5.png",
        [
            (
                "map",
                "Label the map of the Botanical Gardens. Choose the correct letter (A-H) for each attraction.",
                [
                    (19, "Butterfly Pavilion", MAP_LETTERS, "E", "B2"),
                    (20, "Herb Garden", MAP_LETTERS, "D", "B2"),
                    (21, "Shaded Picnic Lawn", MAP_LETTERS, "F", "B2"),
                    (22, "Cactus House", MAP_LETTERS, "A", "B2"),
                    (23, "Garden Shop", MAP_LETTERS, "G", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Woman: Have you started revising for the economics exam next Thursday?
Man: I've been going through my lecture notes, though I keep getting distracted at home.
Woman: Why don't you join our study group in the library? We meet every afternoon at three, and each person explains one chapter to the rest of us. Teaching a topic out loud really shows you what you don't understand yet.
Man: That actually makes a lot of sense. Do you have room for one more?

Extract 2:
Man: On this week's Consumer Watch, we're looking at refillable household cleaners with sustainability analyst Nora Shaw. Nora, why are concentrated refills gaining popularity?
Woman: Mostly because standard cleaning sprays are ninety percent water! Shipping heavy plastic bottles full of water wastes fuel. With tiny dissolvable tablets or pods, you reuse the same spray bottle at home and just add tap water.
Man: Are they as effective as regular sprays?
Woman: In lab tests, yes—the active ingredients are identical.

Extract 3:
Woman: Did you see that the town's historic clocktower is finally reopening to visitors?
Man: Really? It's been covered in scaffolding for almost two years!
Woman: They finished restoring the stone stairs and the original brass clock face last week. Guided tours to the top start this Saturday, and the view over the valley is supposed to be incredible. Only twelve people can go up at a time because the spiral staircase is so narrow.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "Why does the woman recommend the study group?",
                        abc(
                            "The library is quieter than home",
                            "Explaining topics to others reveals gaps in understanding",
                            "The lecturer attends the sessions",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        25,
                        "How does the man respond to the woman's invitation?",
                        abc("He asks if he can join the group", "He prefers to revise alone", "He says he is busy at three"),
                        "a",
                        "B1",
                    ),
                    (
                        26,
                        "According to Nora Shaw, why are regular cleaning sprays wasteful to transport?",
                        abc(
                            "They require refrigerated lorries",
                            "They consist mostly of water",
                            "Their bottles break easily",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "What did laboratory tests show about refillable cleaners?",
                        abc("They work just as well as standard sprays", "They are slightly weaker on grease", "They take longer to dissolve"),
                        "a",
                        "B2",
                    ),
                    (
                        28,
                        "How long was the clocktower closed for restoration?",
                        abc("About six months", "Nearly two years", "Over five years"),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "Why are guided tours limited to twelve people at a time?",
                        abc("There are only twelve safety helmets", "The spiral staircase is very narrow", "The viewing platform is still under repair"),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — How Sleep Consolidates Memory",
        """Narrator: Part 6. You will hear part of a neuroscience lecture on how sleep helps consolidate human memory. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good afternoon, everyone. Today we'll explore why a good night's sleep is essential not just for resting the body, but for locking in everything we learn during the day.

When you study new vocabulary or practise a tennis serve, that information is initially stored in a temporary region of the brain called the hippocampus. Think of it like a small notepad that fills up quickly.

During deep sleep—specifically during slow-wave sleep—the brain replays those neural patterns at high speed. This replay transfers fragile memories from the hippocampus to the neocortex, which acts as the brain's permanent filing cabinet.

Meanwhile, another stage of sleep known as REM sleep, when most vivid dreaming occurs, plays a different role. Research suggests REM sleep helps connect new facts with older knowledge, boosting creative problem-solving.

What happens if we pull an all-nighter before an exam? Brain scans show that sleep-deprived students experience up to a forty percent drop in their ability to form new memories the next day.

Even a short afternoon nap of twenty minutes can refresh attention, though a full ninety-minute cycle is needed to get both deep sleep and REM benefits.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "New memories are first held temporarily in the ___.", None, "hippocampus", "C1"),
                    (31, "During slow-wave sleep, memories move to the ___ for long-term storage.", None, "neocortex", "C1"),
                    (32, "Most vivid dreaming happens during ___ sleep.", None, "REM", "B2"),
                    (33, "Connecting new facts with older knowledge supports creative ___.", None, "problem-solving", "B2"),
                    (34, "Sleep deprivation can cut new memory formation by up to ___ percent.", None, "40", "B2"),
                    (35, "A full sleep cycle lasts about ___ minutes.", None, "90", "B2"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_6_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Woman: Excuse me, is this parcel ready for international shipping?
Man: Almost, madam, but you haven't filled out the green customs declaration form yet. You'll need to list the contents and their approximate value before I can weigh it.
Woman: Oh, sorry—I'll grab a pen and do that right now.

Extract 2:
Announcer: Attention all train passengers. Due to signalling repairs near Brookside, the 17:30 service to Manchester is running approximately fifteen minutes late. Passengers with connecting trains should speak to platform staff on arrival.

Extract 3:
Man: How did your presentation to the board go?
Woman: Better than I feared! I was nervous about the budget slides, so I practised them ten times last night. In the end, they barely asked about the numbers—they were much more interested in our timeline for launching the app.

Extract 4:
Woman: Hi, I'd like to return this woollen jumper I bought on Saturday. It's a bit too tight around the shoulders.
Man: Certainly. Do you have your receipt, and would you like to exchange it for a larger size or get a refund?
Woman: An exchange for a medium, please—I love the colour.

Extract 5:
Man: Are you going to the neighbourhood street party this Sunday?
Woman: I'd planned to bake a lemon cake for the shared table, but my oven stopped heating up yesterday! I'll probably pick up some fresh fruit and lemonade from the market instead.

Extract 6:
Woman: What did you think of the new café on Station Road?
Man: The coffee is roasted on-site and smells amazing, and the staff are super friendly. Just don't go there if you need to work on your laptop—they don't have Wi-Fi and there are hardly any plug sockets.

Extract 7:
Announcer: Welcome to Riverside Cinema. Please ensure all mobile phones are switched to silent mode before the film begins. Emergency exits are clearly marked at the front and rear of Screen 2.

Extract 8:
Man: Did you manage to book a campsite for the bank holiday weekend?
Woman: Just barely! Every pitch by the lake was already gone, so we're in the woodland section about five minutes' walk from the water. At least it'll be quieter under the trees.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "What must the woman do before mailing her parcel?",
                        abc("Repack it in a smaller box", "Complete a customs form", "Pay an express fee"),
                        "b",
                        "B1",
                    ),
                    (
                        2,
                        "What is causing the delay to the 17:30 Manchester train?",
                        abc("Severe weather", "Signalling repairs", "A staff shortage"),
                        "b",
                        "B1",
                    ),
                    (
                        3,
                        "What did the board focus on most during the woman's presentation?",
                        abc("The budget slides", "The app launch timeline", "The marketing graphics"),
                        "b",
                        "B2",
                    ),
                    (
                        4,
                        "What does the woman want to do with the jumper?",
                        abc("Get a full cash refund", "Exchange it for a larger size", "Swap it for a different colour"),
                        "b",
                        "B1",
                    ),
                    (
                        5,
                        "Why isn't the woman baking a cake for the street party?",
                        abc("She ran out of lemons", "Her oven is broken", "Too many people are bringing cakes"),
                        "b",
                        "B1",
                    ),
                    (
                        6,
                        "Why wouldn't the man recommend the new café for remote work?",
                        abc("The music is too loud", "The coffee is overpriced", "There is no Wi-Fi and few sockets"),
                        "c",
                        "B2",
                    ),
                    (
                        7,
                        "What are cinema audience members reminded to do?",
                        abc("Keep their tickets until the end", "Silence their mobile phones", "Use only the rear exit"),
                        "b",
                        "B1",
                    ),
                    (
                        8,
                        "Where is the woman's campsite located?",
                        abc("Right beside the lake", "In the woodland area", "Next to the main car park"),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Guided Castle Tour Booking",
        """Narrator: Part 2. You will hear a man calling a historic castle to book a guided tour for a group of visitors. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Woman: Good morning, Ashford Castle Ticket Office. How can I help?
Man: Hello, I'm organising a day trip for a walking club of sixteen people next month, and we'd like to book a private guided tour.
Woman: We'd be delighted to host you! Which date were you thinking of?
Man: Saturday the twenty-second of October, around eleven in the morning.
Woman: Let me check our schedule. Yes, 11:00 a.m. is available. A private tour lasts seventy-five minutes and covers the Great Hall, the medieval kitchen, and the battlements.
Man: That sounds ideal. What is the group ticket price per person?
Woman: For groups of fifteen or more, it's 14 pounds per person instead of the usual eighteen.
Man: Great! Is there coach parking near the castle?
Woman: Yes, coaches can drop passengers right outside the Stone Gate, then park in the free overflow bay fifty metres down the road.
Man: Wonderful. Also, one of our members uses a wheelchair—is the tour accessible?
Woman: The Great Hall and kitchen are completely step-free, though the battlements have narrow stone steps. We have a virtual tablet tour in the courtyard for anyone who prefers to stay on the ground level.
Man: That's very thoughtful. Should I pay now?
Woman: We just need a booking name—let's put it under your surname, Mr. Bennett, B-E-N-N-E-T-T—and you can settle the balance on arrival.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Number of people in the walking club: ___.", None, "16", "B1"),
                    (10, "Preferred tour start time: ___ a.m.", None, "11", "B1"),
                    (11, "Duration of the private tour: ___ minutes.", None, "75", "B1"),
                    (12, "Discounted group price per person: ___ pounds.", None, "14", "B1"),
                    (13, "Coach drop-off point: outside the ___ Gate.", None, "Stone", "B1"),
                    (14, "Booking surname: Mr. ___.", None, "Bennett", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Volunteering at an Animal Shelter",
        """Narrator: Part 3. You will hear four volunteers talking about helping at a local animal shelter. For questions 15 to 18, choose from the list A to F what each speaker says about their experience. There are two extra letters you do not need to use.

Speaker 1:
Woman: People picture shelter volunteering as cuddling kittens all afternoon, so it was a real wake-up call at first! Ninety percent of my Saturday shift is scrubbing food bowls, sweeping kennels, and folding laundry. It's hard physical work, though knowing the animals are clean and comfortable makes every ache worth it.

Speaker 2:
Man: The most rewarding moment for me isn't actually playing with the dogs—it's watching a nervous rescue dog finally walk out the front door with a loving family. Last month, a shy terrier we'd cared for since winter found his forever home, and the whole team was smiling for days.

Speaker 3:
Woman: I started volunteering because I wanted to adopt a dog myself, and I'm so glad I waited. Looking after different breeds taught me how much daily exercise and training high-energy dogs actually need. I realised a calm older cat fits my flat and work schedule much better.

Speaker 4:
Man: Honestly, I'm not even an animal expert—I help at the reception desk updating adoption profiles and answering phone calls. Using my admin skills frees up the trained kennel staff to spend more time with the animals, which proves there's a role for everyone here.""",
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
                            ["A", "Being surprised by how much practical cleaning work is involved"],
                            ["B", "Feeling happiest when animals are adopted into good homes"],
                            ["C", "Learning what kind of pet suits their own lifestyle"],
                            ["D", "Contributing useful office skills rather than direct animal care"],
                            ["E", "Finding the weekend shifts too early in the morning"],
                            ["F", "Struggling to say goodbye to favourite animals"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Being surprised by how much practical cleaning work is involved"],
                            ["B", "Feeling happiest when animals are adopted into good homes"],
                            ["C", "Learning what kind of pet suits their own lifestyle"],
                            ["D", "Contributing useful office skills rather than direct animal care"],
                            ["E", "Finding the weekend shifts too early in the morning"],
                            ["F", "Struggling to say goodbye to favourite animals"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Being surprised by how much practical cleaning work is involved"],
                            ["B", "Feeling happiest when animals are adopted into good homes"],
                            ["C", "Learning what kind of pet suits their own lifestyle"],
                            ["D", "Contributing useful office skills rather than direct animal care"],
                            ["E", "Finding the weekend shifts too early in the morning"],
                            ["F", "Struggling to say goodbye to favourite animals"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Being surprised by how much practical cleaning work is involved"],
                            ["B", "Feeling happiest when animals are adopted into good homes"],
                            ["C", "Learning what kind of pet suits their own lifestyle"],
                            ["D", "Contributing useful office skills rather than direct animal care"],
                            ["E", "Finding the weekend shifts too early in the morning"],
                            ["F", "Struggling to say goodbye to favourite animals"],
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
        "Part 4: Map Labelling — City History Museum",
        """Narrator: Part 4. You will hear a museum curator giving an orientation talk about the City History Museum. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome to the City History Museum! Please take a moment to look at your floor plan. We are currently standing just inside the FRONT ENTRANCE at the bottom centre.

First, before you head into the galleries, you may want to leave heavy coats or backpacks in our Lockers. Walk straight in from the FRONT ENTRANCE and look to your right, just east of the main walkway near the entrance. That's where the Lockers are located.

Next, for our special exhibition on ancient coins, walk north past the Information Desk in the centre toward the Archive Wing at the top. Directly to the east of the Archive Wing, in the north-east corner of the museum, is the Coin Gallery.

If you're looking for the Museum Café, walk west along Gallery Hallway from the Information Desk. Just north of Gallery Hallway on the mid-west side is the Museum Café, which overlooks our quiet inner courtyard.

For school groups or anyone attending the midday documentary screening, head to the far south-east corner of the ground floor, east of the FRONT ENTRANCE. That large room in the far south-east corner is the Lecture Theatre.

Finally, if you want to explore our hands-on Victorian Street display, continue north past the Information Desk to the north-west corner, just west of the Archive Wing. Enjoy your visit through history!""",
        "/static/maps/dtm_map_6.png",
        [
            (
                "map",
                "Label the map of the City History Museum. Choose the correct letter (A-H) for each room.",
                [
                    (19, "Lockers", MAP_LETTERS, "G", "B2"),
                    (20, "Coin Gallery", MAP_LETTERS, "B", "B2"),
                    (21, "Museum Café", MAP_LETTERS, "C", "B2"),
                    (22, "Lecture Theatre", MAP_LETTERS, "H", "B2"),
                    (23, "Victorian Street", MAP_LETTERS, "A", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Man: Did you hear that our office building is installing solar panels on the roof next month?
Woman: Yes! Management sent an email saying they should cover about thirty percent of the building's daytime electricity use.
Man: That's impressive. Will there be any disruption while they're putting them up?
Woman: Only on the top floor—the roof access stairs will be closed for three days, and the staff terrace will be out of bounds until Friday.

Extract 2:
Woman: Welcome to Bookworm Radio. Today I'm speaking with novelist Samira Patel about writing historical fiction. Samira, how much research do you do before writing a single chapter?
Man: Actually, I spend about four months in archives reading old newspapers, letters, and street maps before I even outline the plot. You need to know what people ate for breakfast and how long a carriage ride took.
Woman: Do readers notice if you get a tiny detail wrong?
Man: Oh, immediately! Once I wrote about a character checking a wristwatch in 1890, and twenty readers emailed me to point out that pocket watches were still the norm then!

Extract 3:
Man: Hey, are you still planning to run the half-marathon in September?
Woman: I am, though I had to change my training plan after hurting my ankle last month.
Man: How's it feeling now?
Woman: Much better, thanks. My physiotherapist advised me to swap two of my weekly runs for swimming sessions so I build stamina without putting extra impact on the joint.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "How much of the building's daytime electricity will the solar panels provide?",
                        abc("About 15%", "About 30%", "About 50%"),
                        "b",
                        "B1",
                    ),
                    (
                        25,
                        "What will be temporarily closed during the installation?",
                        abc("The main car park", "The staff terrace", "The ground-floor canteen"),
                        "b",
                        "B1",
                    ),
                    (
                        26,
                        "How long does Samira Patel spend researching before outlining a novel?",
                        abc("About four weeks", "About four months", "About one year"),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "What mistake did readers point out in one of Samira's books?",
                        abc("An incorrect street name", "A character wearing a wristwatch too early", "A train route that did not exist"),
                        "b",
                        "B2",
                    ),
                    (
                        28,
                        "Why did the woman adjust her half-marathon training plan?",
                        abc("She injured her ankle", "The race date was moved forward", "Her running shoes wore out"),
                        "a",
                        "B1",
                    ),
                    (
                        29,
                        "What did her physiotherapist recommend?",
                        abc("Taking a complete month off", "Replacing two runs with swimming", "Running only on grass"),
                        "b",
                        "B2",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — The History of Bridges",
        """Narrator: Part 6. You will hear part of a civil engineering lecture on the evolution of bridge design. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good morning, everyone. Today we're tracing how engineers have solved one of humanity's oldest challenges: crossing wide rivers and deep valleys.

The earliest permanent bridges were simple beam bridges—essentially a flat log or stone slab resting on two supports. While easy to build, they only work over short distances because the middle bends under heavy weight.

To span wider gaps, the ancient Romans perfected the stone arch bridge. An arch transfers weight outward along its curve into heavy stone supports called abutments at each end. Remarkably, several Roman arch bridges built over two thousand years ago are still standing today.

In the nineteenth century, the Industrial Revolution introduced cast iron and, soon after, steel. Steel allowed engineers to build truss bridges, which use a rigid framework of triangles to distribute forces evenly.

For the longest crossings over harbours and straits, however, nothing beats the suspension bridge. Here, the roadway hangs from vertical cables attached to massive steel cables draped between tall towers.

Modern suspension bridges must also account for wind. After the famous collapse of the Tacoma Narrows Bridge in 1940, engineers began testing scale models in wind tunnels to prevent dangerous vibrations.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "Simple ___ bridges only work over short distances.", None, "beam", "B2"),
                    (31, "Roman arch bridges transfer weight into end supports called ___.", None, "abutments", "C1"),
                    (32, "Truss bridges rely on a rigid framework of ___.", None, "triangles", "B2"),
                    (33, "In a suspension bridge, the roadway hangs from vertical ___.", None, "cables", "B2"),
                    (34, "The Tacoma Narrows Bridge collapsed in ___.", None, "1940", "B2"),
                    (35, "Engineers now test bridge models in ___ to prevent wind vibrations.", None, "wind tunnels", "C1"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_7_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Man: Excuse me, I'm looking for the bicycle repair stand near the train station.
Woman: It's right outside the North Exit, next to the covered bike racks. There's a free air pump there too, though you'll need your own patch kit if you've got a puncture.
Man: Luckily it's just a flat tyre—thanks!

Extract 2:
Announcer: Attention passengers at Terminal 2. Heavy fog has delayed several morning arrivals, so please check with your airline before heading to baggage reclaim. Complimentary tea and water are available at the information kiosk opposite Gate 4.

Extract 3:
Woman: How was your first week at the new marketing agency?
Man: Everyone has been really welcoming, and they paired me with a mentor to learn their software. The only surprise was how noisy the open-plan studio gets around three o'clock when all the teams hold brainstorming calls at once.

Extract 4:
Man: Good morning, Sunnyvale Vet Clinic.
Woman: Hi, I'd like to book an annual vaccination for my cat, Milo. Do you have anything free on Thursday afternoon?
Man: We have a slot at 3:15 with Dr. Evans, or 4:45 with Dr. Kim.
Woman: 3:15 is perfect, thank you.

Extract 5:
Woman: Have you picked a gift for Dad's retirement dinner?
Man: I was going to get him a leather briefcase, then I remembered he won't be commuting anymore! So I bought him a waterproof hiking jacket instead—he's been talking about walking the coastal path all summer.

Extract 6:
Man: Did you enjoy the photography exhibition at the Town Hall?
Woman: Very much! The black-and-white portraits of local fishermen were moving, though I wish the lighting in the back room had been a bit brighter so we could read the captions properly.

Extract 7:
Announcer: Customers in the supermarket, please note that our freshly baked sourdough loaves are now out of the oven in Aisle 1. Due to high demand, there is a limit of two loaves per customer today.

Extract 8:
Woman: Hey, are you still coming to band practice tonight?
Man: Sorry, my car wouldn't start this morning and the mechanic can't look at it until tomorrow. Can someone give me a lift from Elm Street?
Woman: Sure, I'll swing by at seven-fifteen.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "Where is the bicycle repair stand located?",
                        abc("Inside the main ticket hall", "Outside the North Exit", "Behind the bus stop"),
                        "b",
                        "B1",
                    ),
                    (
                        2,
                        "Why are several morning flights delayed?",
                        abc("Heavy fog", "A baggage system fault", "Strong crosswinds"),
                        "a",
                        "B1",
                    ),
                    (
                        3,
                        "What surprised the man about his new workplace?",
                        abc("The software was outdated", "The studio gets noisy in the afternoon", "He had no mentor"),
                        "b",
                        "B2",
                    ),
                    (
                        4,
                        "What time is Milo's vet appointment?",
                        abc("3:15 p.m.", "4:45 p.m.", "5:15 p.m."),
                        "a",
                        "B1",
                    ),
                    (
                        5,
                        "What gift did the man buy for his father?",
                        abc("A leather briefcase", "A waterproof hiking jacket", "A pair of walking boots"),
                        "b",
                        "B1",
                    ),
                    (
                        6,
                        "What minor flaw did the woman notice at the exhibition?",
                        abc("The portraits were too small", "The back room was too dimly lit", "The entrance fee was too high"),
                        "b",
                        "B2",
                    ),
                    (
                        7,
                        "What restriction applies to the sourdough loaves today?",
                        abc("They are only sold after midday", "Customers may buy at most two", "They cannot be sliced in store"),
                        "b",
                        "B1",
                    ),
                    (
                        8,
                        "How will the man get to band practice tonight?",
                        abc("By taking the bus", "Walking from Elm Street", "Getting a lift from the woman"),
                        "c",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Summer Sailing Camp Registration",
        """Narrator: Part 2. You will hear a parent calling a sailing club to register her son for a summer sailing camp. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Man: Good morning, Bayview Sailing Club. Captain Reynolds speaking.
Woman: Hello! I'd like to sign my twelve-year-old son up for your beginner sailing camp in July.
Man: Wonderful! We run five-day camps from Monday to Friday, starting at nine-thirty each morning and finishing at four.
Woman: Great. What does he need to bring each day?
Man: A towel, sunscreen, and a packed lunch. We supply buoyancy aids and wetsuits—just let us know his clothing size beforehand.
Woman: Okay. How much does the five-day camp cost?
Man: The standard price is 210 pounds, which includes a nationally recognised youth sailing certificate at the end of the week.
Woman: That's great value. How many children are in each boat with the instructor?
Man: For beginners, we use stable dinghies with three students and one qualified instructor per boat, so everyone gets hands-on steering practice.
Woman: That sounds very safe. Where do we drop him off on Monday morning?
Man: Come to the Red Boathouse at the end of Harbour Road. Look for the blue club flag by the gate.
Woman: Got it. And what if the weather is too windy to sail?
Man: If winds are unsafe, we run knot-tying workshops and rescue games indoors at the clubhouse. Could I take your son's first name for the list?
Woman: Yes, it's Oliver.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Length of the summer sailing camp: ___ days.", None, "5", "B1"),
                    (10, "Equipment provided by the club: buoyancy aids and ___.", None, "wetsuits", "B1"),
                    (11, "Total camp fee: ___ pounds.", None, "210", "B1"),
                    (12, "Number of students per beginner boat: ___.", None, "3", "B1"),
                    (13, "Drop-off location: the ___ Boathouse.", None, "Red", "B1"),
                    (14, "Child's first name: ___.", None, "Oliver", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Cooking From Scratch",
        """Narrator: Part 3. You will hear four people talking about their decision to cook all their meals from scratch rather than buying ready meals. For questions 15 to 18, choose from the list A to F what each speaker says about the change. There are two extra letters you do not need to use.

Speaker 1:
Man: I used to grab a microwave meal four nights a week because I thought cooking took forever. Once I learned five or six basic recipes—like stir-fries and lentil soup—I realised I can put a hot, fresh dinner on the table in twenty minutes, which is barely longer than preheating an oven.

Speaker 2:
Woman: For me, the biggest difference is knowing exactly what goes into my food. Ready meals always left me feeling sluggish, probably from all the hidden salt and sugar. Since I started making sauces myself, I feel noticeably more energetic throughout the afternoon.

Speaker 3:
Man: To be honest, the first month was messy! Every pot in the kitchen ended up in the sink, and I spent forty minutes washing up after a twenty-minute meal. Learning to clean bowls and chopping boards as I cook was the trick that finally made it sustainable.

Speaker 4:
Woman: Cooking from scratch has turned Sunday afternoons into my favourite part of the week. I put on a podcast, chop vegetables for a big pot of chilli, and freeze four portions for busy weekdays. It feels deeply relaxing rather than like a chore.""",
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
                            ["A", "Discovering that simple home-cooked meals are very quick"],
                            ["B", "Feeling healthier by avoiding hidden salt and sugar"],
                            ["C", "Needing to wash up as they go to manage kitchen mess"],
                            ["D", "Finding batch cooking at weekends a relaxing routine"],
                            ["E", "Spending more money on fresh ingredients than expected"],
                            ["F", "Struggling to find recipes for one person"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Discovering that simple home-cooked meals are very quick"],
                            ["B", "Feeling healthier by avoiding hidden salt and sugar"],
                            ["C", "Needing to wash up as they go to manage kitchen mess"],
                            ["D", "Finding batch cooking at weekends a relaxing routine"],
                            ["E", "Spending more money on fresh ingredients than expected"],
                            ["F", "Struggling to find recipes for one person"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Discovering that simple home-cooked meals are very quick"],
                            ["B", "Feeling healthier by avoiding hidden salt and sugar"],
                            ["C", "Needing to wash up as they go to manage kitchen mess"],
                            ["D", "Finding batch cooking at weekends a relaxing routine"],
                            ["E", "Spending more money on fresh ingredients than expected"],
                            ["F", "Struggling to find recipes for one person"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Discovering that simple home-cooked meals are very quick"],
                            ["B", "Feeling healthier by avoiding hidden salt and sugar"],
                            ["C", "Needing to wash up as they go to manage kitchen mess"],
                            ["D", "Finding batch cooking at weekends a relaxing routine"],
                            ["E", "Spending more money on fresh ingredients than expected"],
                            ["F", "Struggling to find recipes for one person"],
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
        "Part 4: Map Labelling — Seaside Marina Resort",
        """Narrator: Part 4. You will hear a resort host explaining the layout of the Seaside Marina Resort. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome to the Seaside Marina Resort! Let's take a quick look at your map so you know where everything is. We are starting at the HARBOUR GATE at the bottom centre.

First, if you've booked a coastal kayak tour, walk straight north to the Promenade in the centre, then turn right along the Boardwalk. At the far eastern end, just north of the Boardwalk, you'll find the Kayak Launch, right where the calm water begins.

Next, for anyone wanting to pick up snorkelling gear or beach towels, stay near the HARBOUR GATE and look just to the east of the main vertical walkway. That's our Watersports Hut, right across from the Lighthouse Pier on the bottom-left.

If you're looking for a relaxing evening meal overlooking the yachts, walk north past the Promenade toward the Boat Basin at the top centre. Just to the east of the Boat Basin, in the north-east corner, is our Seafood Grill.

Now, for guests who want to use our outdoor heated pool, walk west from the HARBOUR GATE past the Lighthouse Pier. Directly north of the Lighthouse Pier in the south-west corner is the Resort Pool, sheltered from the sea breeze.

Finally, if you'd like to rent a bicycle to explore the coast, walk north from the Promenade and head to the north-west corner, just west of the Boat Basin. That's our Cycle Hire station. Have a wonderful stay!""",
        "/static/maps/dtm_map_7.png",
        [
            (
                "map",
                "Label the map of Seaside Marina Resort. Choose the correct letter (A-H) for each facility.",
                [
                    (19, "Kayak Launch", MAP_LETTERS, "E", "B2"),
                    (20, "Watersports Hut", MAP_LETTERS, "G", "B2"),
                    (21, "Seafood Grill", MAP_LETTERS, "B", "B2"),
                    (22, "Resort Pool", MAP_LETTERS, "F", "B2"),
                    (23, "Cycle Hire", MAP_LETTERS, "A", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Woman: Have you seen the new community fridge they set up outside the town hall?
Man: I walked past it yesterday! How does it work?
Woman: Local supermarkets and residents drop off surplus fresh food—like bread, fruit, and vegetables that are still perfectly good to eat—and anyone in the neighbourhood can take what they need for free.
Man: That's a brilliant way to cut food waste. Do they accept homemade cooked dishes?
Woman: No, for food-safety reasons they only take sealed items or whole fresh produce.

Extract 2:
Man: Today on Career Paths, we're talking to sound designer Elena Gomez, who creates audio effects for video games. Elena, where do you get your sounds from?
Woman: You'd be surprised! We rarely use actual explosions or sword fights. Instead, we record everyday objects—like snapping celery stalks for breaking bones, or shaking a metal baking tray for thunder—and then layer and slow them down on a computer.
Man: What's the hardest part of the job?
Woman: Making sure subtle footsteps or background wind don't overpower the actors' dialogue during tense scenes.

Extract 3:
Woman: Are you going to the night market by the river this Friday?
Man: Definitely! I went last month and tried the spiced dumplings from that corner stall.
Woman: Oh, I heard the queues for food get huge after eight o'clock.
Man: True, so if we get there around six-thirty, we can grab dinner first and then browse the handmade jewellery and vinyl record stalls while the live acoustic band plays.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "Who is allowed to take food from the community fridge?",
                        abc("Only registered volunteers", "Anyone in the neighbourhood", "Only students and pensioners"),
                        "b",
                        "B1",
                    ),
                    (
                        25,
                        "What is NOT accepted at the community fridge?",
                        abc("Homemade cooked meals", "Supermarket bread", "Whole fresh vegetables"),
                        "a",
                        "B1",
                    ),
                    (
                        26,
                        "How does Elena Gomez create thunder effects for games?",
                        abc(
                            "By recording real storms outdoors",
                            "By shaking a metal baking tray",
                            "By synthesising sounds from scratch",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "What does Elena say is the trickiest part of sound design?",
                        abc(
                            "Finding quiet places to record",
                            "Keeping background effects from drowning out dialogue",
                            "Working with outdated computer software",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        28,
                        "Why does the man suggest arriving at the night market at 6:30 p.m.?",
                        abc("The band finishes at seven", "Food queues get very long after eight", "Entry is free before seven"),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "What do they plan to do after eating dinner?",
                        abc("Take a boat ride", "Browse craft and record stalls", "Meet friends at a café"),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — Vertical Farming",
        """Narrator: Part 6. You will hear part of an agricultural science lecture on vertical farming. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good afternoon. Today we're examining vertical farming—a modern method of growing crops in stacked layers indoors, often inside converted warehouses or shipping containers.

Instead of soil, most vertical farms use hydroponics, where plant roots sit in a nutrient-rich water solution. Because the water is recirculated in a closed loop, vertical farms use up to ninety-five percent less water than traditional outdoor fields.

Instead of sunlight, crops grow under energy-efficient LED lamps. Engineers can tune these lights to emit specific red and blue wavelengths, which plants absorb most effectively for photosynthesis.

Another major advantage is location. Because farms can operate right inside city centres, leafy greens reach local supermarkets within hours of harvest rather than travelling thousands of kilometres by lorry.

Of course, vertical farming isn't suitable for every crop yet. High electricity costs mean it works best for fast-growing, high-value produce such as lettuce, spinach, and culinary herbs—not staple grains like wheat or rice.

As renewable energy becomes cheaper, however, vertical farms are expected to play a growing role in feeding expanding urban populations.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "Vertical farms grow crops indoors in ___ layers.", None, "stacked", "B2"),
                    (31, "Plant roots grow in nutrient-rich water using a method called ___.", None, "hydroponics", "C1"),
                    (32, "Closed-loop systems use up to ___ percent less water than open fields.", None, "95", "B2"),
                    (33, "Indoor LED lamps are tuned to emit red and ___ wavelengths.", None, "blue", "B2"),
                    (34, "Producing food inside cities reduces transport distances by ___.", None, "lorry", "B2"),
                    (35, "Staple grains such as ___ are not yet economical to grow indoors.", None, "wheat", "B2"),
                ],
            )
        ],
    ),
]
