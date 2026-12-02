def abc(*texts):
    return [[v, t] for v, t in zip("abc", texts)]

MAP_LETTERS = [[c, c] for c in "ABCDEFGH"]


DTM_LISTENING_1_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Woman: Excuse me, does this train stop at Central Station?
Man: No, this is the express service to the airport. You need the local train on platform four, which leaves in about ten minutes.
Woman: Oh, thank goodness I asked! I'll head over there right away.

Extract 2:
Announcer: Attention all shoppers. Our bakery section on the ground floor will be closing in fifteen minutes for routine cleaning. All fresh bread and pastries are now available at half price until closing time. Thank you for shopping with us.

Extract 3:
Man: How was your weekend trip to the mountains?
Woman: Well, the cabin was lovely and the view was amazing, but it rained nonstop on Saturday so we couldn't go hiking. At least the sun came out on Sunday morning before we drove back.

Extract 4:
Woman: I'm calling to reschedule my dental appointment for Thursday at two o'clock. Something urgent came up at work.
Man: Let me check. We have an opening on Friday at ten in the morning, or Monday afternoon at three.
Woman: Friday morning works best for me.

Extract 5:
Man: Did you finish reading that history book I lent you?
Woman: Almost! I've got about thirty pages left. The chapters on ancient trade routes were fascinating, though I found the introduction a bit slow. I'll bring it back to the office on Wednesday.

Extract 6:
Announcer: Passengers waiting for Flight 402 to Istanbul, please note that boarding has been moved from Gate 12 to Gate 18 due to a late aircraft arrival. Departure time remains unchanged at 16:45.

Extract 7:
Woman: What did you think of the new Italian restaurant on Maple Street?
Man: The pasta was delicious and the portions were generous, but it took nearly forty minutes just to get our starters. I'd probably order takeaway next time instead of eating in.

Extract 8:
Man: Hi Sarah, I'm at the supermarket. Do we need anything for dinner tonight?
Woman: Yes, could you pick up some tomatoes and olive oil? We already have plenty of rice and chicken in the fridge, so don't worry about those.""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "Where does the woman need to go to catch her train?",
                        abc("Platform four", "The airport terminal", "Central Station ticket office"),
                        "a",
                        "B1",
                    ),
                    (
                        2,
                        "What is currently half price in the store?",
                        abc("Cleaning supplies", "Fresh bread and pastries", "All ground-floor items"),
                        "b",
                        "B1",
                    ),
                    (
                        3,
                        "Why couldn't the woman go hiking on Saturday?",
                        abc("The cabin was too far", "She had to drive back early", "The weather was rainy"),
                        "c",
                        "B1",
                    ),
                    (
                        4,
                        "When will the woman's new dental appointment take place?",
                        abc("Thursday at 2:00 p.m.", "Friday at 10:00 a.m.", "Monday at 3:00 p.m."),
                        "b",
                        "B1",
                    ),
                    (
                        5,
                        "What did the woman think of the history book?",
                        abc("The introduction was slow", "The whole book was boring", "The trade routes chapter was confusing"),
                        "a",
                        "B2",
                    ),
                    (
                        6,
                        "What has changed for Flight 402 to Istanbul?",
                        abc("The departure time", "The destination", "The boarding gate"),
                        "c",
                        "B1",
                    ),
                    (
                        7,
                        "What problem did the man have at the Italian restaurant?",
                        abc("The food was too expensive", "The service was very slow", "The portions were too small"),
                        "b",
                        "B1",
                    ),
                    (
                        8,
                        "What does the woman ask the man to buy?",
                        abc("Rice and chicken", "Tomatoes and olive oil", "Chicken and tomatoes"),
                        "b",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Community Library Registration",
        """Narrator: Part 2. You will hear a conversation between a new resident and a librarian about registering for a library card. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Woman: Good morning! Welcome to Oakwood Public Library. How can I help you today?
Man: Hi, I've just moved to the neighbourhood and I'd like to sign up for a library card.
Woman: Of course! It only takes a few minutes. First, could I take your full name and address?
Man: Sure, it's David Miller, and I live at 24 Riverbank Street.
Woman: Great. Do you have a piece of photo identification with you, such as a driving licence or a passport?
Man: Yes, I have my passport right here.
Woman: Thank you. Let me enter that. Now, our standard membership is completely free for local residents. You can borrow up to eight books at a time for a period of three weeks.
Man: That's generous. Are there any late fees if I forget to return a book on time?
Woman: Yes, there is a small charge of fifty pence per day for overdue books, though you can easily renew them online before the due date.
Man: Good to know. Do you also have study rooms or computer access?
Woman: We do! Members get two hours of free computer use every day, and we have quiet study rooms on the second floor. They're open until eight o'clock on weekdays, and five on Saturdays.
Man: Sounds perfect. Oh, and is there a section for language learners? I'm trying to improve my Spanish.
Woman: Yes, we have a whole shelf of Spanish books and audio courses near the café, plus a free conversation club every Thursday evening at six.
Man: I'd love to join that. Thank you so much for your help!""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Applicant's street address: 24 ___ Street.", None, "Riverbank", "B1"),
                    (10, "Document shown for identification: a ___.", None, "passport", "B1"),
                    (11, "Maximum number of books borrowed at one time: ___.", None, "8", "B1"),
                    (12, "Location of the quiet study rooms: the ___ floor.", None, "second", "B1"),
                    (13, "Weekend closing time on Saturdays: ___ o'clock.", None, "5", "B1"),
                    (14, "Day of the Spanish conversation club: ___.", None, "Thursday", "B1"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Remote Work Experiences",
        """Narrator: Part 3. You will hear four different people talking about their experiences of working from home. For questions 15 to 18, choose from the list A to F what each speaker says is the main benefit or challenge of remote work. There are two extra letters you do not need to use.

Speaker 1:
Man: When my company switched to remote work two years ago, I was worried I'd miss the office atmosphere. Actually, the biggest difference for me has been getting two hours of my day back. I used to spend an hour each way stuck in heavy traffic, and now I can use that morning time to go for a run or have a proper breakfast with my family before logging on.

Speaker 2:
Woman: Everyone thinks working from home is so relaxing, but I've found the opposite is true. Because my laptop is sitting on the dining table all evening, I end up checking emails at nine or ten at night. Without a clear physical boundary between the office and my living space, it's really hard to switch off and stop thinking about work.

Speaker 3:
Man: I'm a software developer, and honestly, my productivity has shot up since leaving the open-plan office. At work, colleagues were constantly stopping by my desk to chat or ask quick questions, which broke my concentration. At home, I can put my phone on silent and focus deeply on complex coding tasks for hours without any interruptions.

Speaker 4:
Woman: I enjoy the flexibility of remote work, especially when I need to wait for a delivery or take my dog to the vet. However, I've noticed that I feel quite isolated sometimes. Quick chats by the coffee machine used to spark great ideas and help me feel part of a team, and video calls just don't replace that natural social connection.""",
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
                            ["A", "Saving time by avoiding a daily commute"],
                            ["B", "Difficulty separating work from personal life"],
                            ["C", "Fewer distractions leading to better focus"],
                            ["D", "Feeling lonely due to lack of casual interaction"],
                            ["E", "Saving money on lunches and transport"],
                            ["F", "Technical problems with home internet"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Saving time by avoiding a daily commute"],
                            ["B", "Difficulty separating work from personal life"],
                            ["C", "Fewer distractions leading to better focus"],
                            ["D", "Feeling lonely due to lack of casual interaction"],
                            ["E", "Saving money on lunches and transport"],
                            ["F", "Technical problems with home internet"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Saving time by avoiding a daily commute"],
                            ["B", "Difficulty separating work from personal life"],
                            ["C", "Fewer distractions leading to better focus"],
                            ["D", "Feeling lonely due to lack of casual interaction"],
                            ["E", "Saving money on lunches and transport"],
                            ["F", "Technical problems with home internet"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Saving time by avoiding a daily commute"],
                            ["B", "Difficulty separating work from personal life"],
                            ["C", "Fewer distractions leading to better focus"],
                            ["D", "Feeling lonely due to lack of casual interaction"],
                            ["E", "Saving money on lunches and transport"],
                            ["F", "Technical problems with home internet"],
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
        "Part 4: Map Labelling — Greenfield Community Park",
        """Narrator: Part 4. You will hear a park guide giving an orientation talk about Greenfield Community Park. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Welcome everyone to Greenfield Community Park! Before you head off to explore, let me point out a few key facilities on your map. We are currently standing at the Main Entrance at the bottom center of the map, right on Station Road.

First, if you'd like to rent a bike, head straight through the Main Entrance onto Main Avenue. Just a few steps inside, on your right-hand side—that's the south-east area near the entrance—you'll find the Bicycle Rental station. It's very convenient if you want to start cycling right away.

Next, for anyone looking for refreshments, walk north along Main Avenue until you reach the central intersection where Main Avenue meets the Central Footpath, right by the Fountain. Look just north-west of the Fountain, and you'll spot our Outdoor Café, which has lovely shaded seating overlooking the water.

If you're interested in rare plants, continue north past the Fountain along Main Avenue toward the top of the park. On the left side of Main Avenue—to the east of the North Woods in the north-west section—is our Botanical Greenhouse. It's heated year-round and well worth a visit.

Now, if you'd like to go rowing, head over to the north-east side of the park where the Duck Pond is located. Directly south of the Duck Pond, on the far eastern edge just north of the Central Footpath, you'll find the Boat Hire Dock where you can rent small wooden rowboats.

Finally, for those who brought lunch or need a quiet spot in the south-west corner, walk past the Car Park to its western side. Right there in the far south-west corner, just to the left of the Car Park, is our sheltered Picnic Area with wooden tables and bins. Enjoy your day in the park!""",
        "/static/maps/dtm_map_1.png",
        [
            (
                "map",
                "Label the map of Greenfield Community Park. Choose the correct letter (A-H) for each facility.",
                [
                    (19, "Bicycle Rental", MAP_LETTERS, "G", "B2"),
                    (20, "Outdoor Café", MAP_LETTERS, "D", "B2"),
                    (21, "Botanical Greenhouse", MAP_LETTERS, "A", "B2"),
                    (22, "Boat Hire Dock", MAP_LETTERS, "E", "B2"),
                    (23, "Picnic Area", MAP_LETTERS, "F", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Woman: Have you noticed how many people are switching to electric scooters in the city centre?
Man: Yes, they're everywhere! Honestly, I'm thinking of getting one myself. The bus has been so unreliable lately, and driving takes twice as long during rush hour.
Woman: I get that, though you have to be careful where you ride them. A colleague of mine got fined last week for riding on the pavement.
Man: Good point. I'd definitely stick to the cycle lanes and wear a helmet. The only thing holding me back right now is the cost of a good model with decent battery life.

Extract 2:
Woman: Welcome to the Podcast on Urban Gardening. Today I'm speaking with Dr. Alan Price, who helped design the new rooftop gardens in our city. Alan, why are rooftop gardens becoming so popular?
Man: Well, aside from looking attractive, they play a vital role in cooling down buildings during hot summers. The soil and plants absorb heat instead of concrete reflecting it. Plus, they soak up heavy rainwater, which reduces pressure on city drains during storms.
Woman: And can residents actually grow food up there?
Man: Absolutely. In fact, three of our downtown rooftops now supply fresh herbs and salad greens to local cafés.

Extract 3:
Man: Did you see the announcement about the museum's new evening hours?
Woman: No, what's changing?
Man: Starting next month, they'll stay open until nine o'clock every Friday night, and admission after six will be completely free for students.
Woman: That's fantastic! I've been meaning to see the photography exhibition, but I always have classes during the day. Do we need to book tickets online in advance?
Man: Only if you want to attend the special guided tour at seven. For general entry, you can just walk right in.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "Why is the man considering buying an electric scooter?",
                        abc(
                            "His car is currently broken",
                            "Public buses are unreliable and driving is slow",
                            "His colleague recommended a cheap model",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        25,
                        "What is stopping the man from buying one immediately?",
                        abc(
                            "The price of a reliable model",
                            "The lack of cycle lanes in his area",
                            "Strict rules about wearing helmets",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        26,
                        "According to Dr. Price, what is one environmental benefit of rooftop gardens?",
                        abc(
                            "They replace all street-level parks",
                            "They absorb rainwater and reduce drain pressure",
                            "They generate electricity for the building",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "What are three downtown rooftops currently used for?",
                        abc(
                            "Hosting weekend farmers' markets",
                            "Training university botany students",
                            "Growing herbs and salad greens for local cafés",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        28,
                        "Who can enter the museum for free on Friday evenings?",
                        abc("All local residents", "Students arriving after 6:00 p.m.", "Anyone visiting the photography exhibition"),
                        "b",
                        "B1",
                    ),
                    (
                        29,
                        "When is advance online booking required?",
                        abc("For the 7:00 p.m. guided tour", "For all Friday evening visits", "For student group visits"),
                        "a",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        6,
        "Part 6: Academic Lecture — Honeybee Communication",
        """Narrator: Part 6. You will hear part of a biology lecture on how honeybees communicate. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Good afternoon, everyone. Today we're going to examine one of the most remarkable communication systems in the insect world: the honeybee waggle dance.

Back in the 1940s, the Austrian scientist Karl von Frisch discovered that honeybees don't just fly around randomly looking for nectar. When a scout bee finds a rich source of flowers, she returns to the hive and performs a figure-eight movement on the vertical honeycomb. This is what we call the waggle dance.

Through this dance, the bee communicates two crucial pieces of information: distance and direction. Let's start with direction. Inside a dark hive, bees cannot see the sun directly, so they use gravity as a reference point. The angle of the straight central run relative to vertical straight up tells the other bees the exact angle they need to fly relative to the sun.

Now, what about distance? That's determined by the duration of the waggle phase—the part where the bee vibrates her abdomen. Roughly speaking, one second of waggling corresponds to about one kilometre of flight. So if a bee waggles for two seconds, the food source is approximately two kilometres away.

Interestingly, bees also adjust their dance based on wind conditions. If they had to fly against a strong headwind, they spend more energy, and their dance actually signals a slightly longer distance than the true geographical measurement.

Finally, how do other bees follow the dance in complete darkness? They don't watch it with their eyes. Instead, they touch the dancer with their antennae and detect air vibrations produced by her wings. This allows dozens of recruits to decode the message and fly straight to the flowers.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "The honeybee waggle dance was discovered in the ___ by Karl von Frisch.", None, "1940s", "B2"),
                    (31, "The scout bee performs a ___ movement on the honeycomb.", None, "figure-eight", "B2"),
                    (32, "Inside the dark hive, bees use ___ as a reference point for direction.", None, "gravity", "C1"),
                    (33, "One second of waggling indicates a distance of about ___.", None, "one kilometre", "B2"),
                    (34, "Flying against a strong ___ causes bees to signal a longer distance.", None, "headwind", "C1"),
                    (35, "Other bees follow the dance using their ___ to sense wing vibrations.", None, "antennae", "C1"),
                ],
            )
        ],
    ),
]


DTM_LISTENING_2_PARTS = [
    (
        1,
        "Part 1: Short Extracts",
        """Narrator: Part 1. You will hear eight short extracts. For each question, choose the correct answer, A, B, or C.

Extract 1:
Man: Excuse me, is this seat taken?
Woman: No, go ahead. Just be careful—I think the table wobbles a little bit on that side.
Man: Thanks for the warning! I'll put my coffee cup on the other side just to be safe.

Extract 2:
Announcer: Welcome to the City Science Museum. Please note that flash photography is not permitted inside the Dinosaur Hall, as bright lights can damage some of the older displays. Feel free to take photos without flash in all other galleries.

Extract 3:
Woman: Have you started packing for our camping trip yet?
Man: Almost done. I've packed the tent, sleeping bags, and a torch. I just need to pick up some extra batteries on the way home because the spare ones I found in the drawer are dead.

Extract 4:
Man: Good morning, Greenline Customer Service. How can I help?
Woman: Hi, I ordered a winter coat online five days ago, and the tracking page says it was delivered yesterday, but nothing arrived at my house.
Man: I'm sorry to hear that. Let me check the courier's delivery photo and see which address they left it at.

Extract 5:
Woman: Are you going to the photography workshop this Saturday?
Man: I'd love to, but I've been asked to cover a shift at the bookshop. Hopefully they'll run another session next month so I don't miss out completely.

Extract 6:
Announcer: Attention passengers on the 14:20 coach to Oxford. Due to roadworks on the ring road, there will be a delay of approximately twenty minutes. Refreshment vouchers are available at the main ticket desk.

Extract 7:
Man: What did you think of the film last night?
Woman: Honestly, the acting was brilliant and the soundtrack was unforgettable, though I thought the ending felt a bit rushed. Still, I'm glad we went to see it on the big screen.

Extract 8:
Woman: Hey Tom, did you remember to water the plants while I was away?
Man: Yes, I watered all the ones in the living room on Tuesday and Friday. Oh, wait—did you also have some on the balcony? I completely forgot to check out there!""",
        None,
        [
            (
                "mcq",
                "Listen to the eight short extracts and choose the best answer (a, b, or c) for each question.",
                [
                    (
                        1,
                        "What does the woman warn the man about?",
                        abc("The coffee is very hot", "The seat is reserved", "The table is unsteady"),
                        "c",
                        "B1",
                    ),
                    (
                        2,
                        "What rule applies in the Dinosaur Hall?",
                        abc("No flash photography", "No cameras allowed at all", "No food or drinks"),
                        "a",
                        "B1",
                    ),
                    (
                        3,
                        "What does the man still need to buy for the camping trip?",
                        abc("A new torch", "Extra batteries", "A sleeping bag"),
                        "b",
                        "B1",
                    ),
                    (
                        4,
                        "Why is the woman calling customer service?",
                        abc(
                            "Her coat is the wrong size",
                            "She wants to cancel her order",
                            "Her parcel did not arrive",
                        ),
                        "c",
                        "B1",
                    ),
                    (
                        5,
                        "Why can't the man attend the photography workshop?",
                        abc("He has to work at a bookshop", "The workshop is already full", "He is travelling next month"),
                        "a",
                        "B1",
                    ),
                    (
                        6,
                        "What is causing the delay to the Oxford coach?",
                        abc("Bad weather conditions", "Roadworks on the ring road", "A mechanical problem"),
                        "b",
                        "B1",
                    ),
                    (
                        7,
                        "What criticism does the woman make of the film?",
                        abc("The acting was weak", "The soundtrack was too loud", "The ending felt rushed"),
                        "c",
                        "B2",
                    ),
                    (
                        8,
                        "Which plants did Tom forget to water?",
                        abc("The ones on the balcony", "The ones in the living room", "All of the plants"),
                        "a",
                        "B1",
                    ),
                ],
            )
        ],
    ),
    (
        2,
        "Part 2: Fitness Centre Membership",
        """Narrator: Part 2. You will hear a phone conversation between a receptionist at a fitness centre and a woman enquiring about membership. Complete the notes below. Write ONE WORD OR A NUMBER for each answer.

Man: Good afternoon, Riverside Fitness Centre, Mark speaking. How can I help you?
Woman: Hi Mark, I'm interested in joining the gym and wanted to ask about your membership options.
Man: Certainly! We have two main plans. Our off-peak membership costs thirty-five pounds a month, which gives you access between nine in the morning and four in the afternoon. Or we have an all-day plan for fifty pounds a month.
Woman: I work until five, so I'd definitely need the all-day plan. Does that include the swimming pool?
Man: Yes, both plans include full access to the gym floor, the twenty-five-metre pool, and the sauna.
Woman: That's great. Do you offer any group classes, like yoga or cycling?
Man: We do! Yoga classes run every Tuesday and Thursday evening, and indoor cycling is on Mondays and Wednesdays. All group classes are included in your monthly fee—you just need to book your spot via our mobile app.
Woman: Sounds very convenient. Is there a joining fee for new members?
Man: Normally there's a twenty-pound registration fee, but we're running a special promotion this month, so it's completely free if you sign up before Friday.
Woman: Oh, wonderful! What do I need to bring on my first visit?
Man: Just a pair of clean trainers, a water bottle, and a small padlock for the changing room lockers. We provide fresh towels at reception.
Woman: Thanks, Mark! I'll pop in tomorrow afternoon to sign up.""",
        None,
        [
            (
                "gap_fill",
                "Complete the notes below. Write ONE WORD OR A NUMBER for each answer.",
                [
                    (9, "Cost of the all-day membership plan: £___ per month.", None, "50", "B1"),
                    (10, "Length of the swimming pool: ___ metres.", None, "25", "B1"),
                    (11, "Yoga classes are held on Tuesdays and ___.", None, "Thursdays", "B1"),
                    (12, "Members book classes using the centre's mobile ___.", None, "app", "B1"),
                    (13, "The registration fee is free if you sign up before ___.", None, "Friday", "B1"),
                    (14, "Visitors must bring a small ___ for the lockers.", None, "padlock", "B2"),
                ],
            )
        ],
    ),
    (
        3,
        "Part 3: Choosing a University Major",
        """Narrator: Part 3. You will hear four university students talking about how they chose their major. For questions 15 to 18, choose from the list A to F the main reason each speaker chose their subject. There are two extra letters you do not need to use.

Speaker 1:
Woman: When I was in high school, I wasn't sure what to study at university. Then, in my final year, we had an incredible chemistry teacher who brought every lesson to life with real-world experiments. She encouraged me to enter a national science competition, and that experience convinced me to major in chemical engineering.

Speaker 2:
Man: I've always loved creative writing, and my parents wanted me to study law, but I ended up choosing computer science. Honestly, I looked closely at graduate employment statistics and starting salaries, and it was clear that tech skills open doors in almost every industry. Having financial security right after graduation was my top priority.

Speaker 3:
Woman: Both of my older brothers are doctors, and my parents run a pharmacy, so healthcare was always part of dinner-table conversations growing up. Naturally, I felt drawn to studying public health because I grew up surrounded by people who cared deeply about medicine and community wellbeing.

Speaker 4:
Man: Before starting university, I took a gap year and volunteered at a wildlife conservation project in Costa Rica. Spending six months tracking sea turtles and seeing the impact of plastic pollution up close completely changed my perspective. As soon as I got home, I switched my application to environmental science.""",
        None,
        [
            (
                "match",
                "Match each speaker (15-18) with the main reason they chose their university major (A-F). There are two extra letters.",
                [
                    (
                        15,
                        "Speaker 1",
                        [
                            ["A", "Inspiration from a school teacher"],
                            ["B", "Strong job prospects and salary"],
                            ["C", "Influence of family background"],
                            ["D", "A transformative gap-year experience"],
                            ["E", "Winning a university scholarship"],
                            ["F", "Following a close friend's choice"],
                        ],
                        "A",
                        "B2",
                    ),
                    (
                        16,
                        "Speaker 2",
                        [
                            ["A", "Inspiration from a school teacher"],
                            ["B", "Strong job prospects and salary"],
                            ["C", "Influence of family background"],
                            ["D", "A transformative gap-year experience"],
                            ["E", "Winning a university scholarship"],
                            ["F", "Following a close friend's choice"],
                        ],
                        "B",
                        "B2",
                    ),
                    (
                        17,
                        "Speaker 3",
                        [
                            ["A", "Inspiration from a school teacher"],
                            ["B", "Strong job prospects and salary"],
                            ["C", "Influence of family background"],
                            ["D", "A transformative gap-year experience"],
                            ["E", "Winning a university scholarship"],
                            ["F", "Following a close friend's choice"],
                        ],
                        "C",
                        "B2",
                    ),
                    (
                        18,
                        "Speaker 4",
                        [
                            ["A", "Inspiration from a school teacher"],
                            ["B", "Strong job prospects and salary"],
                            ["C", "Influence of family background"],
                            ["D", "A transformative gap-year experience"],
                            ["E", "Winning a university scholarship"],
                            ["F", "Following a close friend's choice"],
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
        "Part 4: Map Labelling — Central University Campus",
        """Narrator: Part 4. You will hear a student ambassador giving a tour of Central University Campus. Label the map below by choosing the correct letter, A to H, for questions 19 to 23.

Guide: Hello new students, and welcome to Central University Campus! Let's look at your campus map so you can find your way around during orientation week. We're starting at the South Gate Entrance at the bottom center of the map, on University Boulevard.

As you walk in through the South Gate onto the Main Walkway, look immediately to your right—in the south-center area just east of the Main Walkway near the gate. That building is the Student Information Centre, where you can collect your ID cards and timetables.

Now, if you head to the south-west corner of the campus where the Bus Stop is located, look just north—right above the Bus Stop. That's the Campus Bookshop, where you can buy textbooks and stationery before classes begin.

Next, let's walk all the way north along the Main Walkway past the Clock Tower until you reach the Main Library at the top center of the map. Directly to the east—on the right-hand side of the Main Library in the north-east corner—is our modern Science Laboratory building.

From the Clock Tower in the center, if you follow the West Wing Corridor to the left, you'll see a large building on the west side just north of the West Wing Corridor. That is the Arts Auditorium, which hosts guest lectures, concerts, and student theatre productions.

Finally, for those of you looking for recreation, head toward the far south-east corner of the campus—south of the corridor and east of the Main Walkway. Right there in the far south-east corner is the Sports Hall, featuring indoor basketball courts and a climbing wall. Enjoy your first week on campus!""",
        "/static/maps/dtm_map_2.png",
        [
            (
                "map",
                "Label the map of Central University Campus. Choose the correct letter (A-H) for each building.",
                [
                    (19, "Student Information Centre", MAP_LETTERS, "G", "B2"),
                    (20, "Campus Bookshop", MAP_LETTERS, "F", "B2"),
                    (21, "Science Laboratory", MAP_LETTERS, "B", "B2"),
                    (22, "Arts Auditorium", MAP_LETTERS, "C", "B2"),
                    (23, "Sports Hall", MAP_LETTERS, "H", "B2"),
                ],
            )
        ],
    ),
    (
        5,
        "Part 5: Longer Extracts",
        """Narrator: Part 5. You will hear three short extracts. For each extract, there are two questions. Choose the correct answer, A, B, or C.

Extract 1:
Man: Did you hear that our local cinema is closing down at the end of the month?
Woman: Oh no, really? I've been going there since I was a child! Why is it closing?
Man: Apparently, ticket sales have dropped since the new shopping mall opened with a huge twelve-screen multiplex. The old cinema just couldn't afford the rent anymore.
Woman: That's such a shame. I loved their classic film nights on Wednesdays. Maybe the community could start a petition to save it as a cultural centre.

Extract 2:
Man: Today on Tech Today, we're talking to Maya Lin about sleep-tracking apps. Maya, do these apps actually help people sleep better?
Woman: Well, they're great for raising awareness. Many users don't realise how late they're actually going to bed until they see a weekly chart. However, doctors warn against becoming obsessed with the data. Checking your sleep score every morning and worrying about a low number can actually create anxiety and make sleep worse.
Man: So moderation is key.
Woman: Exactly. Use the data as a general guide, not a strict medical diagnosis.

Extract 3:
Woman: Hi Leo, how's the new flat?
Man: It's really bright and spacious, and it's only a five-minute walk from the train station. The only downside is that the neighbours upstairs play the piano quite late at night.
Woman: Have you spoken to them about it?
Man: Not yet. I'm going to bake some biscuits tomorrow and introduce myself politely first, then mention that I have to wake up early for work.""",
        None,
        [
            (
                "mcq",
                "Listen to the three extracts and choose the best answer (a, b, or c) for questions 24 to 29.",
                [
                    (
                        24,
                        "Why is the local cinema closing?",
                        abc(
                            "The building needs expensive repairs",
                            "Competition from a new multiplex reduced ticket sales",
                            "The owner is retiring",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        25,
                        "What does the woman suggest doing?",
                        abc(
                            "Starting a petition to turn it into a cultural centre",
                            "Organising a final classic film night",
                            "Visiting the new shopping mall cinema instead",
                        ),
                        "a",
                        "B2",
                    ),
                    (
                        26,
                        "What is one positive effect of sleep-tracking apps mentioned by Maya?",
                        abc(
                            "They can cure serious sleep disorders",
                            "They help users notice their late bedtimes",
                            "They automatically silence phone notifications",
                        ),
                        "b",
                        "B2",
                    ),
                    (
                        27,
                        "Why can sleep trackers sometimes make sleep worse?",
                        abc(
                            "The bright screen keeps users awake",
                            "The sensors are uncomfortable to wear",
                            "Worrying about low scores causes anxiety",
                        ),
                        "c",
                        "B2",
                    ),
                    (
                        28,
                        "What does Leo like about his new flat?",
                        abc("It is close to the train station", "It has very quiet neighbours", "It has a large balcony"),
                        "a",
                        "B1",
                    ),
                    (
                        29,
                        "How does Leo plan to handle the noise issue?",
                        abc(
                            "Write a formal complaint to the landlord",
                            "Introduce himself politely with homemade biscuits",
                            "Buy earplugs so he can wake up early",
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
        "Part 6: Academic Lecture — History of Timekeeping",
        """Narrator: Part 6. You will hear part of a history lecture on early timekeeping devices. Complete the notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.

Lecturer: Welcome to today's lecture on the history of timekeeping. Long before mechanical clocks or digital watches existed, ancient civilisations needed reliable ways to measure the passage of hours.

The earliest device was the sundial, which dates back to around 1500 BCE in ancient Egypt. A sundial uses the shadow cast by a central pointer onto a marked surface as the sun moves across the sky. Of course, sundials had one obvious limitation: they were useless at night or on cloudy days.

To solve that problem, ancient engineers developed the water clock, also known as a clepsydra. Instead of relying on sunlight, a water clock measured time by the steady flow of water from one container into another. Water clocks were used inside courtrooms in ancient Athens to limit the length of speeches!

Later, during the Middle Ages in Europe, hourglasses became popular, especially among sailors. Unlike water clocks, an hourglass filled with fine sand was not affected by the rocking motion of a ship at sea, making it much more reliable for navigation.

The real breakthrough came in the late thirteenth century with the invention of the first mechanical clocks in European towns. These early clocks were huge iron machines placed in church towers. Interestingly, they didn't have clock faces or hands at first—they simply rang a bell every hour to signal the time to the whole community.""",
        None,
        [
            (
                "gap_fill",
                "Complete the lecture notes below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.",
                [
                    (30, "The earliest sundials appeared around ___ BCE in ancient Egypt.", None, "1500", "B2"),
                    (31, "Sundials could not be used at night or on ___ days.", None, "cloudy", "B1"),
                    (32, "Another name for a water clock is a ___.", None, "clepsydra", "C1"),
                    (33, "In ancient Athens, water clocks were used to time speeches in ___.", None, "courtrooms", "B2"),
                    (34, "Sailors preferred hourglasses because they were unaffected by a ship's ___.", None, "rocking motion", "C1"),
                    (35, "Early mechanical tower clocks had no hands and instead rang a ___.", None, "bell", "B2"),
                ],
            )
        ],
    ),
]
