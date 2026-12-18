"""NAPLAN-style Reading papers (English papers 1, 5, 9, 13, 17): four texts each.

Two longer texts come from english_texts.TEXTS; two short texts (posters, menus,
invitations, poems...) are written here. In multiple choice the correct option is
listed first unless the options have a natural order; the renderer moves it to a
balanced position.
"""
from english_q import B, L, M

SHORT = {
    "science_club": ("Junior Science Club", "poster", [
        '<div class="poster"><div class="ph">JUNIOR SCIENCE CLUB</div><p><i>Do you love asking questions? Join us and become a scientist!</i></p>'
        "<p><b>When:</b> Every Wednesday, 3:30 pm – 4:30 pm (Term 2)<br><b>Where:</b> Room 12 (next to the library)<br>"
        "<b>Who:</b> Students in Years 2, 3 and 4</p><p><b>What we will do:</b> make slime, build bridges out of paper, launch bottle rockets "
        "and look at bugs under a microscope.</p><p><b>Bring:</b> an old shirt to keep your clothes clean, and a water bottle.<br>"
        "<b>Cost:</b> $2 each week (to pay for materials)</p><p><b>Places are limited — only 20 students!</b> Hand your form to Ms Lee by Friday 2 May.</p></div>"]),
    "snail": ("The Snail <small style=\"font-weight:400\">(a poem)</small>", "poem", [
        '<div class="poem">A snail is never in a rush,<br>He slides along through mud and mush.<br>He carries home upon his back,<br>And leaves behind a silver track.</div>',
        '<div class="poem">When raindrops fall, he likes to roam,<br>When sun comes out, he hides at home.<br>He pulls his body in so tight,<br>And waits inside till it is night.</div>',
        '<div class="poem">So if you’re ever feeling slow,<br>Remember snails have far to go —<br>They never hurry, never race,<br>But still they reach their special place.</div>']),
    "menu": ("Sunny Café — Kids’ Menu", "menu", [
        '<table class="menu"><tr><th colspan="2">FOOD</th></tr><tr><td>Mini pizza (cheese and tomato) <small>add ham + 50c</small></td><td>$5.50</td></tr>'
        "<tr><td>Pasta bowl (tomato sauce or butter)</td><td>$6.00</td></tr><tr><td>Fish and chips</td><td>$7.50</td></tr>"
        "<tr><td>Pancakes with maple syrup or berries <small>(only before 11 am)</small></td><td>$4.50</td></tr><tr><td>Fruit cup</td><td>$3.00</td></tr>"
        '<tr><th colspan="2">DRINKS</th></tr><tr><td>Juice</td><td>$2.50</td></tr><tr><td>Milkshake (chocolate, strawberry or vanilla)</td><td>$4.00</td></tr>'
        "<tr><td>Water</td><td>free</td></tr></table>"
        "<p>★ Every kids’ meal comes with a free sticker!<br>Please tell our staff about any allergies before you order.</p>"]),
    "lost_dog": ("Lost Dog", "poster", [
        '<div class="poster"><div class="ph">LOST DOG — PLEASE HELP!</div><p><b>Name:</b> Rusty<br><b>What he looks like:</b> a small brown and white '
        "Jack Russell terrier<br><b>Last seen:</b> Saturday 14 June, near Elm Street Park, at about 4 pm<br><b>Wearing:</b> a red collar with a silver bell</p>"
        "<p>Rusty is friendly but shy. If you see him, please don’t chase him — he may run away. Call his name softly and offer him a treat.</p>"
        "<p><b>REWARD</b> for his safe return! Please phone Sam’s family.</p></div>"]),
    "invitation": ("Zara’s Pirate Party", "invitation", [
        '<div class="poster"><div class="ph">Ahoy, shipmates!</div><p style="text-align:center">You are invited to <b>ZARA’S PIRATE PARTY</b><br>Zara is turning 8!</p>'
        "<p><b>Date:</b> Saturday 9 August<br><b>Time:</b> 2:00 pm – 4:30 pm<br><b>Place:</b> Zara’s house, 15 Bay Road, Seaview</p>"
        "<p>Dress up as a pirate — there will be a prize for the best costume! We will have a treasure hunt, face painting and a pirate cake.</p>"
        "<p>Please let us know if you can come by <b>Monday 4 August</b>. Text Zara’s dad, Mr Ali.</p></div>"]),
    "emu": ("Fact File: The Emu", "fact file", [
        '<table class="menu"><tr><td><b>Type of animal</b></td><td>bird (but it cannot fly)</td></tr><tr><td><b>Height</b></td><td>up to 1.9 metres — taller than most adults</td></tr>'
        "<tr><td><b>Weight</b></td><td>30 to 45 kilograms</td></tr><tr><td><b>Speed</b></td><td>can run at up to 50 kilometres an hour</td></tr>"
        "<tr><td><b>Food</b></td><td>plants, seeds, fruit and insects</td></tr><tr><td><b>Home</b></td><td>most of mainland Australia, but not rainforests</td></tr>"
        "<tr><td><b>Eggs</b></td><td>dark green, about the size of a large avocado. The <b>father</b> sits on the eggs for about 8 weeks.</td></tr>"
        "<tr><td><b>Fun fact</b></td><td>The emu is on the Australian coat of arms, together with the kangaroo.</td></tr></table>"]),
    "library": ("Hillside Library — School Holiday Program", "program", [
        "<p>All activities are free. <b>Bookings are needed</b> for the Comic Drawing Workshop.</p>"
        '<table class="menu"><tr><th>Day</th><th>Time</th><th>Activity</th><th>Ages</th><th>How long</th></tr>'
        "<tr><td>Monday</td><td>10:00 am</td><td>Story Time with puppets</td><td>3–6</td><td>45 minutes</td></tr>"
        "<tr><td>Tuesday</td><td>2:00 pm</td><td>Lego Challenge</td><td>6–12</td><td>1 hour</td></tr>"
        "<tr><td>Wednesday</td><td>11:00 am</td><td>Comic Drawing Workshop</td><td>8–12</td><td>1½ hours</td></tr>"
        "<tr><td>Thursday</td><td>10:30 am</td><td>Science Show: Fizz and Pop!</td><td>all ages</td><td>1 hour</td></tr>"
        "<tr><td>Friday</td><td>1:00 pm</td><td>Movie Afternoon</td><td>all ages</td><td>2 hours</td></tr></table>"
        "<p><b>Please note:</b> children under 8 must stay with an adult at all times.</p>"]),
    "water_park": ("Splash! Water Park", "advertisement", [
        '<div class="poster"><div class="ph">SPLASH! WATER PARK<br><small>Summer’s coolest day out!</small></div>'
        "<p>Zoom down the giant Twister slide! Float along the Lazy River! Brave the Bucket Drop — 500 litres of water falling on your head!</p>"
        "<p>✔ 15 slides for all ages &nbsp; ✔ Toddler splash zone &nbsp; ✔ Lifeguards on duty all day</p>"
        "<p><b>Prices:</b> Children under 3: FREE · Children $18 · Adults $25<br><b>SPECIAL OFFER:</b> Family pass (2 adults + 2 children) only $70!</p>"
        "<p>Open 9 am – 5 pm every day in summer. Don’t miss out — the fun is waiting!</p></div>"]),
    "fire_drill": ("Fire Drill — What To Do", "procedure", [
        "<p><b>When you hear the long, loud bell:</b></p><ol style=\"margin:0 0 4px;padding-left:22px\"><li>Stop what you are doing and stay calm.</li>"
        "<li>Leave your bags and belongings behind.</li><li>Line up quietly at the classroom door with your teacher.</li>"
        "<li>Walk — do not run — to the assembly area on the oval.</li><li>Sit down in your class line so your teacher can check the roll.</li>"
        "<li>Wait until a teacher says it is safe to go back inside.</li></ol>"
        "<p><b>Remember:</b> never go back into the building to get something you left behind!</p>"]),
    "parrot": ("The Talking Parrot <small style=\"font-weight:400\">(a comic strip)</small>", "comic", [
        '<div class="comic"><div><b>1</b> <b>GRAN:</b> This is Captain, my new parrot. He can talk!<br><b>MAX:</b> Really? Say hello, Captain!</div>'
        "<div><b>2</b> <b>CAPTAIN:</b> <i>(says nothing)</i><br><b>MAX:</b> Hmm… maybe he’s shy.</div>"
        "<div><b>3</b> <b>MAX:</b> <i>(whispering)</i> Captain, would you like a cracker?<br><b>CAPTAIN:</b> <i>(flapping his wings)</i> CRACKER! CRACKER! CRACKER!</div>"
        "<div><b>4</b> <b>GRAN:</b> <i>(laughing)</i> He only talks when there’s food!<br><b>MAX:</b> Just like me!</div></div>"]),
}

# paper -> list of (text key, questions). Keys found in SHORT are short texts; the rest are in english_texts.TEXTS.
READING = {
    1: [
        ("the_swimming_carnival", [
            M("Which race was Isla in?", ["the 50-metre freestyle", "the 100-metre freestyle", "the backstroke", "the relay"], 0),
            M("“Isla’s tummy felt full of butterflies” means Isla felt", ["nervous.", "hungry.", "sick.", "sleepy."], 0),
            M("What could Isla do <b>last year</b>?", ["swim only half a lap", "swim the whole race", "dive into the pool", "win a ribbon"], 0),
            B("Who is Mr Ray?", "Isla’s (swimming) coach", wide=True),
            M("Why did Isla say “Long arms, big kicks” to herself?", ["to help herself keep going when it got hard", "to make the other girls slow down", "because her mum told her to", "to remember the rules of the race"], 0),
            M("“The cold water took her breath away” means", ["the water was so cold it made her gasp", "Isla forgot to breathe", "the water was very deep", "Isla swallowed some water"], 0),
            M("Mum was “waving a towel like a flag”. This shows Mum was", ["proud and excited", "cold", "trying to dry Isla", "telling Isla to come back"], 0),
            M("Which sentence best sums up the story?", ["Isla worked hard and was proud of how much she had improved.", "Isla won the race easily.", "Isla was scared of the water.", "Isla’s coach swam in the race."], 0)]),
        ("volcanoes", [
            M("What is magma?", ["melted rock under the ground", "a kind of mountain", "a volcano scientist", "a kind of gas"], 0),
            L("What is the difference between <b>magma</b> and <b>lava</b>?", "Magma is melted rock under the ground; once it comes out of the volcano it is called lava."),
            M("Lava can be hotter than", ["100 °C.", "500 °C.", "1000 °C.", "10 000 °C."], 2),
            M("How can eruptions build a volcano into a mountain?", ["Lava cools into new rock, which piles up over many years.", "The gas pushes the mountain higher.", "Scientists build it up.", "The ground shakes it into shape."], 0),
            M("A volcano that will <b>never</b> erupt again is", ["extinct.", "dormant.", "active.", "sleeping."], 0),
            B("Why do volcanologists measure the ground shaking and the gases?", "so they can warn people if an eruption might be coming", wide=True),
            M("Why is the word <i>‘sleeping’</i> in quotation marks?", ["It is a nickname — dormant volcanoes are not really asleep.", "Someone is speaking.", "It is the title of the text.", "It is spelt wrongly."], 0),
            M("This text is", ["an information report.", "a story.", "a poem.", "a set of instructions."], 0)]),
        ("science_club", [
            M("How often does the club meet?", ["once a week", "every day", "once a month", "twice a week"], 0),
            M("How long is each club session?", ["half an hour", "one hour", "one and a half hours", "two hours"], 1),
            M("Why should students bring an old shirt?", ["to keep their clothes clean", "to keep warm", "to wear in the photo", "to give to Ms Lee"], 0),
            M("Who <b>cannot</b> join the club?", ["a Year 1 student", "a Year 2 student", "a Year 3 student", "a Year 4 student"], 0),
            B("What is the $2 each week used for?", "materials (the things they use)", wide=True),
            M("“Places are limited” means", ["only a certain number of students can join", "the club is far away", "students must run to get a place", "the club costs a lot"], 0),
            M("Which activity is <b>not</b> on the poster?", ["cooking pancakes", "making slime", "building paper bridges", "launching bottle rockets"], 0)]),
        ("snail", [
            M("What does the snail carry on his back?", ["his home", "some food", "a raindrop", "a silver track"], 0),
            M("Which two words from the poem <b>rhyme</b>?", ["rush / mush", "back / home", "roam / tight", "slow / race"], 0),
            M("The “silver track” is most likely", ["the shiny trail the snail leaves behind", "a train line", "a piece of jewellery", "a river"], 0),
            M("When does the snail like to roam (move about)?", ["when it rains", "when it is sunny", "at lunchtime", "only in winter"], 0),
            B("What does the snail do when the sun comes out?", "he hides at home (pulls into his shell)", wide=True),
            M("What is the message of the last verse?", ["Going slowly is fine — you still get there in the end.", "Snails are faster than people.", "You should always hurry.", "Stay at home when it is sunny."], 0),
            M("The poet calls the snail “he”. This shows the poet", ["writes about the snail like a character", "knows the snail is lost", "keeps the snail as a pet", "is talking about two snails"], 0)]),
    ],
    5: [
        ("the_robot_who_wanted_to_", [
            M("What was Bolt’s job?", ["lifting boxes from one belt to another", "fixing music players", "dancing at parties", "cleaning the floor"], 0),
            M("The writer repeats “Lift, turn, drop. Lift, turn, drop.” to show that", ["Bolt’s work was the same every day", "Bolt was dancing", "Bolt was broken", "the factory was noisy"], 0),
            M("What made Bolt start tapping his feet?", ["music from the park next door", "the other robots", "Dot’s singing", "the birthday party"], 0),
            M("At first, Dot thought that", ["robots should work, not dance", "Bolt was a good dancer", "music was too quiet", "the party would be fun"], 0),
            B("What happened when Bolt tried spinning?", "he fell over", wide=True),
            L("Why did everyone groan at the factory’s birthday party?", "The music player broke, so there was no music."),
            M("How did Bolt save the party?", ["He made a beat with his feet and hands.", "He fixed the music player.", "He sang a song.", "He went to the park to get music."], 0),
            M("What does Dot learn at the end?", ["Robots can do more than just work.", "Robots should never dance.", "Music is too loud.", "Parties are boring."], 0)]),
        ("koalas", [
            M("Why are koalas not really bears?", ["They are marsupials.", "They live in trees.", "They sleep a lot.", "They eat leaves."], 0),
            B("What is a baby koala called?", "a joey"),
            M("How long does a joey stay in its mother’s pouch?", ["about six months", "about six weeks", "about a year", "about 20 hours"], 0),
            M("How much can an adult koala eat in a day?", ["about half a kilogram of leaves", "about 20 kilograms of leaves", "one gum leaf", "about six leaves"], 0),
            L("Why do koalas sleep for up to 20 hours a day?", "Gum leaves are tough and don’t give much energy, so koalas sleep to save energy."),
            M("In paragraph 4, what is “a bit like thumbs”?", ["two fingers on each front paw", "the koala’s claws", "the koala’s arms", "the gum leaves"], 0),
            M("Why are koalas in danger in many places?", ["Their forests are being cleared and burnt.", "They eat too many leaves.", "They sleep too much.", "They live in pouches."], 0),
            M("“Koalas eat almost nothing except gum leaves” means", ["koalas eat mostly gum leaves", "koalas hardly eat at all", "koalas eat lots of different foods", "koalas only eat at night"], 0)]),
        ("menu", [
            M("How much is fish and chips?", ["$4.50", "$5.50", "$6.00", "$7.50"], 3),
            M("Which food can you only order before 11 am?", ["pancakes", "mini pizza", "pasta bowl", "fruit cup"], 0),
            B("How much is a mini pizza <b>with ham</b>?", "$6.00", "$5.50 + 50c"),
            B("Which drink costs nothing?", "water"),
            M("What does every kids’ meal come with?", ["a free sticker", "a free drink", "a free fruit cup", "free ham"], 0),
            M("Why does the menu ask people to tell staff about allergies?", ["so the café doesn’t serve food that could make someone sick", "so the food comes faster", "so the café can give a free sticker", "so people pay less"], 0),
            L("Mia has $7. She wants a pasta bowl and a juice. Does she have enough money? Explain.", "No — $6.00 + $2.50 = $8.50, which is more than $7."),
        ]),
        ("lost_dog", [
            M("What is the purpose of this poster?", ["to help find a lost dog", "to sell a dog", "to tell people about a dog show", "to give advice about training dogs"], 0),
            B("Where was Rusty last seen?", "near Elm Street Park", wide=True),
            M("How could you recognise Rusty?", ["He wears a red collar with a silver bell.", "He wears a blue collar.", "He is big and black.", "He has a long tail and spots."], 0),
            M("Why should you <b>not</b> chase Rusty?", ["He may run away.", "He might bite.", "He is too fast.", "He is tired."], 0),
            M("“Rusty is friendly but shy.” <b>Shy</b> means", ["a bit nervous with people he doesn’t know", "very angry", "very sleepy", "very noisy"], 0),
            B("What will the person who returns Rusty get?", "a reward"),
            B("Which word on the poster tells you that Rusty is not a big dog?", "small")]),
    ],
    9: [
        ("the_lighthouse_cat", [
            M("Where was the lighthouse?", ["on a rocky island at the edge of the sea", "on top of a mountain", "in the middle of a town", "next to a river"], 0),
            B("How many stairs did Mr Finn climb each evening?", "103"),
            M("What was the lamp for?", ["to warn ships to keep away from the rocks", "to light Mr Finn’s house", "to help Pepper see", "to catch fish"], 0),
            M("Why couldn’t Mr Finn switch on the lamp that night?", ["He hurt his ankle.", "The power was off.", "He was asleep.", "He was out fishing."], 0),
            L("How did Pepper know what to do?", "She had watched Mr Finn press the big red button every evening."),
            M("“The lamp blazed.” <b>Blazed</b> means", ["shone very brightly", "caught fire", "switched off", "made a loud noise"], 0),
            M("How did the fishermen say thank you?", ["They gave Mr Finn oranges and Pepper a fish.", "They gave Pepper a new collar.", "They fixed the lighthouse.", "They took Mr Finn to hospital."], 0),
            M("When Mr Finn says Pepper is “the smartest one on this island”, he feels", ["proud of her", "angry with her", "worried about her", "bored"], 0)]),
        ("the_great_barrier_reef", [
            M("Where is the Great Barrier Reef?", ["off the coast of Queensland", "off the coast of Tasmania", "in the middle of Australia", "in New Zealand"], 0),
            M("What is coral really made of?", ["millions of tiny animals called polyps", "colourful rocks", "sea plants", "sand"], 0),
            L("How does a coral reef form? Use the text.", "Each polyp builds a hard skeleton; over thousands of years the skeletons pile up to form a reef."),
            B("How many kinds of sea turtles live on the reef?", "six (6)"),
            M("Where do corals get their bright colours?", ["from tiny plants called algae", "from the fish", "from the sand", "from the sunlight"], 0),
            M("What happens during coral bleaching?", ["The coral pushes out the algae and turns white.", "People paint the coral white.", "The coral grows faster.", "Fish eat the coral."], 0),
            M("Which of these would <b>harm</b> the reef?", ["standing on coral while snorkelling", "taking rubbish home", "using less energy", "looking at the fish"], 0),
            M("The writer says the reef “can be seen from space” to show", ["how big the reef is", "that astronauts visit it", "that it is very bright", "how far away it is"], 0)]),
        ("invitation", [
            B("How old will Zara be?", "8"),
            M("How long will the party last?", ["2 hours", "2 and a half hours", "3 hours", "4 and a half hours"], 1),
            M("What should guests wear?", ["a pirate costume", "their school uniform", "swimmers", "a party hat"], 0),
            M("Which is <b>not</b> going to happen at the party?", ["swimming", "a treasure hunt", "face painting", "a pirate cake"], 0),
            M("Why should guests reply by Monday 4 August?", ["so the family knows how many people are coming", "so they can win a prize", "because the party is on Monday", "so they can buy a costume"], 0),
            M("“Ahoy, shipmates!” is", ["a greeting that sounds like something a pirate would say", "the name of a ship", "Zara’s address", "a rule for the party"], 0),
            B("Who should guests text?", "Mr Ali (Zara’s dad)", wide=True)]),
        ("emu", [
            M("Can an emu fly?", ["No", "Yes", "only short distances", "only when it is young"], 0),
            M("Who sits on the emu eggs?", ["the father", "the mother", "both parents", "nobody"], 0),
            B("What colour are emu eggs?", "dark green"),
            M("How fast can an emu run?", ["up to 5 km an hour", "up to 15 km an hour", "up to 50 km an hour", "up to 500 km an hour"], 2),
            M("Where do emus <b>not</b> live?", ["in rainforests", "in most of mainland Australia", "in grassland", "in the bush"], 0),
            M("Why is this text set out as a fact file (a table)?", ["so you can find the facts quickly", "so it rhymes", "to tell a story", "to make it longer"], 0),
            B("Which animal is on the coat of arms with the emu?", "the kangaroo")]),
    ],
    13: [
        ("the_dragon_who_was_afrai", [
            M("What was Ember’s secret?", ["Ember was afraid of the dark.", "Ember couldn’t breathe fire.", "Ember couldn’t fly.", "Ember was very old."], 0),
            L("What did Ember do every evening when the sun went down?", "Crept into the deepest part of the cave and hid under a wing."),
            M("How did the other dragons react to Ember’s fear?", ["They laughed.", "They helped.", "They were also scared.", "They didn’t know."], 0),
            M("Why did the mountain goat come to the cave?", ["Her kid had fallen onto a ledge.", "She was hungry.", "She wanted to sleep in the cave.", "She was afraid of Ember."], 0),
            M("“Ember’s knees shook” shows Ember felt", ["scared", "cold", "tired", "excited"], 0),
            M("What was Ember’s idea?", ["to breathe a small flame to light the way", "to wait until morning", "to ask the other dragons to go", "to fly very fast"], 0),
            M("“The dark pulled back like a curtain” means", ["the light made the darkness move away", "someone opened the curtains", "the night became windy", "the cave door closed"], 0),
            M("What is the main message of the story?", ["You may already have what you need to be brave.", "Dragons are always brave.", "Never go out at night.", "Goats should stay away from cliffs."], 0)]),
        ("antarctica", [
            B("Antarctica is the coldest, windiest and {box} continent on Earth.", "driest"),
            M("In some places the ice is", ["more than 4 kilometres deep", "about 4 metres deep", "about 40 centimetres deep", "melting away"], 0),
            M("What is the coldest temperature ever measured on Earth?", ["minus 89 °C", "minus 9 °C", "0 °C", "minus 189 °C"], 0),
            M("Who stays in Antarctica?", ["scientists, in research stations", "families, in towns", "nobody ever goes there", "farmers"], 0),
            M("Where do penguins, seals and seabirds live?", ["around the coast", "in the middle", "under the ice", "on the mountains"], 0),
            L("What do emperor penguin fathers do in winter?", "They keep the eggs warm on their feet."),
            M("What happens in summer in Antarctica?", ["The sun does not set for weeks.", "It rains every day.", "The ice all melts.", "It is dark all day."], 0),
            M("The writer compares minus 89 °C with a home freezer to", ["help readers imagine how cold it is", "tell readers to buy a freezer", "explain how freezers work", "show that freezers are colder"], 0)]),
        ("library", [
            B("On which day is the Lego Challenge?", "Tuesday"),
            M("Which activity is for the youngest children?", ["Story Time with puppets", "Lego Challenge", "Comic Drawing Workshop", "Movie Afternoon"], 0),
            M("Which activity do you need to book?", ["Comic Drawing Workshop", "Science Show", "Story Time", "Movie Afternoon"], 0),
            M("How much does the Science Show cost?", ["nothing — it is free", "$2", "$5", "$10"], 0),
            L("A 7-year-old wants to go to the Comic Drawing Workshop. Can they? Explain.", "No — it is for ages 8 to 12."),
            B("What time will the Movie Afternoon finish?", "3:00 pm", "1:00 pm + 2 hours"),
            M("What does the note say?", ["Children under 8 must stay with an adult.", "Everyone must book.", "Bring your own Lego.", "The library is closed on Friday."], 0)]),
        ("water_park", [
            M("What is the main purpose of this text?", ["to persuade people to visit the water park", "to explain how to swim", "to tell a story about a slide", "to give the history of the park"], 0),
            B("How much would 2 adults and 2 children pay <b>without</b> the family pass?", "$86", "$25 + $25 + $18 + $18"),
            B("How much does a family save by buying the family pass?", "$16", "$86 − $70", ext=True),
            M("Which word makes the Twister slide sound exciting?", ["Zoom", "slide", "the", "down"], 0),
            M("Why does the advertisement mention “Lifeguards on duty all day”?", ["to make parents feel the park is safe", "to say the park is closed", "to ask people to become lifeguards", "to show the slides are slow"], 0),
            M("“Don’t miss out — the fun is waiting!” tries to", ["make readers want to go soon", "tell readers the park is full", "warn readers about danger", "explain the prices"], 0),
            M("Which sentence is a <b>fact</b>, not an opinion?", ["The park is open 9 am to 5 pm every day in summer.", "It is summer’s coolest day out!", "The fun is waiting!", "The Twister is the best slide ever."], 0)]),
    ],
    17: [
        ("lost_at_the_show", [
            B("What was Sam holding as they squeezed through the crowd?", "Dad’s hand", wide=True),
            M("When did Sam let go of Dad’s hand?", ["when he clapped at the wood-chopping", "when he bought fairy floss", "when he saw the cows", "when he got on a ride"], 0),
            M("“All he could see were legs, prams and showbags.” This shows that", ["Sam was small and the crowd was big", "Sam was looking at the ground", "Sam wanted a showbag", "the show was nearly empty"], 0),
            L("What had Dad told Sam to do if he got lost?", "Stay where you are and find someone in a uniform.", "both parts needed"),
            M("Who did Sam ask for help?", ["a woman in a yellow vest", "a man selling fairy floss", "a farmer", "another child"], 0),
            M("What did Sam tell the woman about Dad?", ["his name and that he wore a blue cap", "his phone number", "where he parked the car", "what he looked like as a child"], 0),
            M("How long did it take for Dad to come?", ["less than five minutes", "about an hour", "all afternoon", "until the show closed"], 0),
            M("Dad says, “You did exactly the right thing.” He means that Sam", ["followed the safety plan", "found the fairy floss", "won a prize", "ran around looking for him"], 0)]),
        ("wombats", [
            M("What is unusual about a wombat’s pouch?", ["It faces backwards.", "It is very big.", "It has two openings.", "It is on its back."], 0),
            L("Why is a backwards pouch useful for a wombat?", "Dirt doesn’t get in when the mother is digging."),
            M("When do wombats come out to eat?", ["at night", "in the morning", "at midday", "only in winter"], 0),
            B("What do wombats eat?", "grasses and roots", wide=True),
            M("How does a wombat stop a predator following it into its burrow?", ["It blocks the tunnel with its tough bottom.", "It digs a new tunnel.", "It runs out the back.", "It hides under leaves."], 0),
            B("What shape is wombat poo?", "cubes (square)"),
            M("Why don’t the cubes roll away?", ["because they are square", "because they are wet", "because wombats hold them", "because they are very small"], 0),
            M("“Wombats may look slow, <b>but</b> they can run at up to 40 km an hour.” The word <b>but</b> tells you", ["something surprising is coming", "the sentence is a question", "the writer is unsure", "wombats are slow"], 0)]),
        ("fire_drill", [
            M("What is the purpose of this text?", ["to tell students what to do in a fire drill", "to tell a story about a fire", "to explain how fires start", "to describe the school oval"], 0),
            B("What signal starts the fire drill?", "the long, loud bell", wide=True),
            B("Where is the assembly area?", "on the oval"),
            M("What should you do with your school bag?", ["leave it behind", "take it with you", "give it to your teacher", "put it on your desk"], 0),
            M("Why does the text say “Walk — do not run”?", ["Running could cause accidents.", "Walking is faster.", "The oval is far away.", "Teachers like walking."], 0),
            M("Why do classes sit in lines on the oval?", ["so the teacher can check everyone is there", "so they can have a rest", "so they can eat lunch", "so they can see the building"], 0),
            M("Which step comes straight after lining up at the classroom door?", ["walking to the assembly area", "stopping what you are doing", "leaving your bags", "sitting in your class line"], 0)]),
        ("parrot", [
            B("Who owns Captain?", "Gran"),
            M("In panel 2, why does Max think Captain isn’t talking?", ["Captain might be shy.", "Captain is asleep.", "Captain is hungry.", "Captain is sick."], 0),
            M("What made Captain talk?", ["hearing the word cracker", "Max saying hello", "Gran laughing", "music"], 0),
            M("The words in brackets, like <i>(flapping his wings)</i>, tell the reader", ["what a character is doing", "what a character says", "the name of the comic", "who drew the comic"], 0),
            B("How many times does Captain say “cracker”?", "3"),
            M("Which word best describes Captain in panel 3?", ["excited", "sleepy", "scared", "sad"], 0),
            M("Why is Max’s last line funny?", ["Max is saying that he gets excited about food too.", "Max is a parrot.", "Max doesn’t like crackers.", "Max is cross with Gran."], 0)]),
    ],
}
