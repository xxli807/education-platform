"""OC-style Reading content, sets 1-5 (all texts are original).

Each set has the same five parts as the official OC Reading paper:
  story     narrative extract + 6 multiple-choice questions
  cloze     passage with 6 numbered gaps, 4 word choices each
  poem      poem + 5 multiple-choice questions
  gaps      information text with 5 sentences removed; a bank of 6 sentences (1 extra)
  extracts  four short extracts A-D on one theme + 6 "which extract" questions
In every multiple-choice list below the CORRECT option is written FIRST; the
renderer shuffles the options (with a fixed seed) and records the letter.
"""


def Q(prompt, *opts, note=""):
    return dict(prompt=prompt, opts=list(opts), note=note)


READING = {}

# =============================================================== SET 1
READING[1] = dict(
    story=("The Night Market", [
        "Every Thursday evening, the car park behind the library turned into a night market. Strings of coloured bulbs were hung between the lamp posts, and the air filled with the smell of grilled corn, cinnamon doughnuts and spicy noodles.",
        "Priya had begged for weeks to help at Nani’s stall, where her grandmother sold hand-painted paper lanterns. “You may help,” Nani had said at last, “but a stall is not a playground. You must be patient with every customer, even the slow ones.”",
        "At first Priya loved it. She arranged the lanterns by colour and switched on the little torch inside each one, so that they glowed like jewels. But by eight o’clock her feet ached, and a man in a grey coat had been turning the same blue lantern over in his hands for ten whole minutes.",
        "Priya sighed loudly. Nani gave her a look that could have frozen the noodles.",
        "At last the man held the lantern up to the light. “My daughter is in hospital,” he said quietly. “She can’t see the night sky from her window. I wanted to find something that looked like the stars.”",
        "Priya’s cheeks burned. Without a word, she reached under the table and brought out the lantern she had painted herself that afternoon — dark blue, with hundreds of tiny white dots. “This one has the whole sky on it,” she said.",
        "The man smiled for the first time. As he walked away, Nani squeezed Priya’s shoulder. “Now,” she whispered, “you are a stallholder.”"], [
        Q("Why did Nani tell Priya that “a stall is not a playground”?", "She wanted Priya to understand that helping was serious work.", "She was worried that Priya would break the lanterns.", "There was no room at the market for games.", "Priya had misbehaved at the playground."),
        Q("The lanterns “glowed like jewels” because", "small torches had been switched on inside them.", "the coloured bulbs were shining on them.", "they had been painted gold.", "the moon was very bright."),
        Q("“Nani gave her a look that could have frozen the noodles.” This tells us that Nani", "did not approve of Priya’s sigh.", "was feeling cold.", "wanted some noodles.", "was confused by the customer."),
        Q("Why had the man been looking at the blue lantern for so long?", "He was searching for a lantern that looked like the night sky.", "He could not afford to buy it.", "He did not like the colour blue.", "He was waiting for Nani to finish talking."),
        Q("Why did Priya’s cheeks burn?", "She felt ashamed of how impatient she had been.", "She was standing too close to the noodle stall.", "She had been sunburnt that afternoon.", "She was proud of her own lantern."),
        Q("What does Nani mean when she says, “Now you are a stallholder”?", "Priya has learnt what really matters when serving customers.", "Priya is now old enough to own the stall.", "Priya has sold more lanterns than Nani.", "Priya is allowed to go home."),
    ]),
    cloze=("Pebble", "Last winter, a tiny grey kitten (7) ________ into our garden during a storm. It was soaked and shivering, so Mum wrapped it in a towel and (8) ________ it near the heater. We put up posters all around the neighbourhood, but nobody came to (9) ________ it. After two weeks, Mum said we could keep the kitten if we (10) ________ to look after it properly. We named her Pebble. Now Pebble is far too (11) ________ to fit in a towel, and she still (12) ________ the warmest spot in the house — right in front of the heater.", [
        ["wandered", "wondered", "wandering", "wander"],
        ["placed", "planted", "pleased", "plunged"],
        ["collect", "correct", "connect", "collapse"],
        ["promised", "pretended", "prevented", "punished"],
        ["large", "little", "gentle", "loud"],
        ["claims", "climbs", "clams", "complains"],
    ]),
    poem=("Grandad’s Shed", [
        "Grandad’s shed is a dragon’s cave,\ndusty and dark and deep,\nwhere rusty tools hang on the walls\nlike bats that have gone to sleep.",
        "There are jars of nails and twisted wire,\na bike with one flat tyre,\na radio that crackles songs\nfrom long ago, and a choir.",
        "He says it’s just an old tin shed\nfor fixing broken things,\nbut I have watched him mend a kite\nand give a sparrow wings."], [
        Q("The poet compares the shed to a dragon’s cave because it is", "dark and full of mysterious things.", "on fire.", "home to a wild animal.", "very hot inside."),
        Q("The tools hanging on the walls are compared to", "sleeping bats.", "dragons.", "sparrows.", "twisted wire."),
        Q("In the line “a radio that crackles songs”, the word <i>crackles</i> suggests that the radio", "is old.", "is brand new.", "plays only choir music.", "cannot be turned on."),
        Q("How does Grandad describe his shed?", "as just an old shed for fixing things", "as a dragon’s cave", "as a home for birds", "as a music room"),
        Q("The last two lines suggest that the speaker thinks Grandad", "can do wonderful things in his shed, like helping a hurt bird fly again.", "should throw away his broken things.", "is building a pair of wings to fly.", "spends too much time in the shed."),
    ]),
    gaps=("Lighthouses", [
        "For hundreds of years, lighthouses have helped sailors find their way safely at night. [20] Most were built on rocky headlands or on small islands, where ships were in the most danger.",
        "Each lighthouse has its own pattern of flashes. [21] By counting the flashes, a sailor can work out exactly which lighthouse they are looking at, and so where their ship is.",
        "In the past, every lighthouse needed a keeper. [22] Keepers often lived with their families in small cottages beside the tower, sometimes many kilometres from the nearest town.",
        "Today, almost all lighthouses are automatic. [23] Even so, many lighthouses are still working, because a bright light can be seen even when a ship’s electronic equipment breaks down.",
        "Some old lighthouses have been turned into museums. [24]"], [
        "Their bright beams warn ships to stay away from dangerous rocks.",
        "One might flash twice every ten seconds, while another flashes once every five seconds.",
        "This person climbed the tower every evening to light the lamp and keep it burning all night.",
        "Modern ships use satellites to find their position, so lighthouses are not as important as they once were.",
        "Visitors can climb the narrow stairs and look out over the sea, just as the keepers did.",
        "Some sailors keep a pet cat on board their ship."]),
    extracts=("Water", [
        "Mila stood at the edge of the sea, her toes sinking into the cold, wet sand. Each wave rushed towards her, fizzing and hissing, then slid away again as if it had changed its mind. She had been nervous about the ocean all summer, but today she took one step forward, then another, and laughed as the water swirled around her ankles.",
        "About two-thirds of your body is made of water. You lose water every day when you breathe, sweat and go to the toilet, so it needs to be replaced. Losing even a small amount can make you feel tired or grumpy, or give you a headache. Most children need about five to eight glasses of water a day.",
        "Every drop counts! A running tap can waste up to ten litres of water a minute, so turn it off while you brush your teeth. Try to keep your showers under four minutes, and only run the dishwasher when it is full. If every family made these small changes, our dams would stay fuller for longer.",
        "More than two thousand years ago, the Romans built huge stone channels called aqueducts. These carried fresh water from the mountains to their cities, sometimes over distances of more than 50 kilometres. Some aqueducts crossed deep valleys on tall bridges made of arches, and a few are still standing today."], [
        ("Which extract gives the reader advice?", 2),
        ("Which extract is about something people built long ago?", 3),
        ("Which extract describes a character overcoming a fear?", 0),
        ("Which extract explains what can happen if your body does not get enough water?", 1),
        ("Which extract describes something that is not alive as if it could think?", 0),
        ("Which extract suggests that small changes by many people can add up?", 2),
    ]),
)

# =============================================================== SET 2
READING[2] = dict(
    story=("The Spelling Bee", [
        "Theo’s hands were sweating so much that he had to wipe them on his shorts. Only two spellers were left on the stage of the school hall: Theo, and a tall girl from Year 4 called Harriet, who had won the spelling bee the year before.",
        "“Theo,” said Mrs Okafor, “your word is <i>necessary</i>.”",
        "Theo closed his eyes. He could hear his dad’s voice from the kitchen table, where they had practised every night for a month: <i>One collar, two sleeves. One C, two S’s.</i>",
        "“Necessary,” he said slowly. “N-E-C-E-S-S-A-R-Y. Necessary.”",
        "“Correct.”",
        "Harriet stepped up to the microphone. Her word was <i>rhythm</i>. She took a deep breath, then spelt it perfectly without even pausing. The audience clapped.",
        "The words grew harder and harder. Theo spelt <i>separate</i> and <i>mischievous</i>. Harriet spelt <i>accommodate</i> and <i>conscience</i>. Neither of them made a mistake.",
        "At last Mrs Okafor looked up from her list and laughed. “I’m afraid I’ve run out of words,” she said. “This year we have two champions.”",
        "Harriet turned and held out her hand. “Good spelling,” she said with a grin. Theo shook it, and for the first time all afternoon, his hands were perfectly dry."], [
        Q("Why were Theo’s hands sweating at the start of the story?", "He was nervous.", "The hall was very hot.", "He had been running.", "He had just shaken hands with Harriet."),
        Q("“One collar, two sleeves” was a trick to help Theo remember", "how many Cs and Ss are in <i>necessary</i>.", "how to iron his school shirt.", "what to wear on the stage.", "the order of the words in the list."),
        Q("What do we learn about Harriet?", "She had won the spelling bee before.", "She was in Year 3.", "She made a mistake spelling <i>rhythm</i>.", "She was Theo’s older sister."),
        Q("Why did the spelling bee end with two champions?", "Mrs Okafor ran out of words.", "Theo and Harriet asked to share the prize.", "The audience voted for both of them.", "It was time for lunch."),
        Q("Harriet’s words “Good spelling” show that she", "is a good sport.", "is upset about not winning alone.", "only cares about herself.", "does not like Theo."),
        Q("Why were Theo’s hands “perfectly dry” at the end?", "He was no longer nervous.", "He had wiped them on his shorts.", "Harriet had given him a towel.", "The hall had cooled down."),
    ]),
    cloze=("Making Bread", "Making bread takes time, but it is not difficult. First, (7) ________ flour, yeast, salt and warm water in a large bowl. Then knead the dough for ten minutes until it feels smooth and (8) ________. Cover the bowl with a tea towel and leave it somewhere warm. As the yeast works, the dough will slowly (9) ________ to twice its size. This can take about an hour, so be (10) ________! Next, shape the dough into a loaf and bake it in a hot oven. You will know it is ready when it is golden brown and sounds (11) ________ when you tap the bottom. Let it cool a little before you cut it, (12) ________ it may be hard to slice.", [
        ["mix", "mixes", "mixing", "mixed"],
        ["stretchy", "crunchy", "stormy", "spotted"],
        ["rise", "raise", "rose", "rising"],
        ["patient", "patients", "patience", "patiently"],
        ["hollow", "hallway", "holly", "holy"],
        ["or", "and", "so", "until"],
    ]),
    poem=("I Am the Wind", [
        "I am the wind. You cannot see me,\nbut watch the washing dance;\nI tug the kites from children’s hands\nand make the treetops prance.",
        "I whistle down the chimney pots,\nI rattle every gate,\nI chase the leaves along the street\nand never once am late.",
        "But when the evening settles in\nand all the birds have flown,\nI curl up in the valley’s arms\nand hum myself to sleep alone."], [
        Q("Who is speaking in the poem?", "the wind", "a child", "a bird", "the valley"),
        Q("How can we tell the wind is there, even though we cannot see it?", "by watching the things it moves, like washing and kites", "by listening to the birds sing", "by looking at the valley", "by counting the chimney pots"),
        Q("Which word in the first verse suggests the trees are moving in a lively, playful way?", "prance", "tug", "watch", "see"),
        Q("In the second verse, the wind seems", "busy and full of energy.", "sad and lonely.", "quiet and calm.", "frightened."),
        Q("How does the mood change in the last verse?", "It becomes calm and peaceful.", "It becomes angry.", "It becomes funny.", "It stays exactly the same."),
    ]),
    gaps=("The Platypus", [
        "The platypus is one of the strangest animals in the world. [20] When the first platypus skin was sent to England in 1799, some scientists thought it was a joke and looked for the stitches!",
        "The platypus lives in rivers and creeks in eastern Australia. [21] It closes its eyes, ears and nose underwater and finds its food using its bill.",
        "The bill is covered in special sensors. [22] This helps the platypus find worms, shrimps and insect larvae hidden in the mud.",
        "The platypus is also one of only a few mammals that lay eggs. [23] When the babies hatch, they drink milk from their mother.",
        "Male platypuses have a sharp spur on each back leg. [24] A sting can be very painful for a person, but it is not deadly."], [
        "It has a bill like a duck, a tail like a beaver and feet like an otter.",
        "It is a shy animal that is most active at dawn and dusk.",
        "They can sense the tiny electric signals made by the muscles of moving animals.",
        "The female lays one to three eggs in a burrow dug into the riverbank.",
        "The spur can inject venom, which males use mainly when they fight each other.",
        "Kangaroos also carry their babies in a pouch."]),
    extracts=("Night", [
        "I had begged to sleep in the tent in the backyard, but now that my torch was off, every sound seemed enormous. Something scratched along the fence. Something thumped onto the roof of the shed. I pulled my sleeping bag up to my nose and told myself it was only the possum. Probably.",
        "Many animals are nocturnal, which means they sleep during the day and are active at night. Owls have huge eyes that let in as much light as possible, and they can turn their heads almost all the way around. Bats find their way in the dark by making high squeaks and listening for the echoes.",
        "Two hundred years ago, nights were very dark. Most homes were lit by candles or smoky oil lamps, and many people went to bed soon after sunset to save money. In the cities, lamplighters walked the streets each evening, lighting the gas lamps one by one with a long pole.",
        "Please switch off your outdoor lights when you don’t need them! Bright lights at night hide the stars from our view. They also confuse baby sea turtles, which hatch at night and crawl towards the brightest light. The turtles should head for the moonlight on the sea, not for houses and roads."], [
        ("Which extract describes animals that are active at night?", 1),
        ("Which extract tries to persuade readers to do something?", 3),
        ("Which extract tells about life in the past?", 2),
        ("Which extract is told by someone who is a little bit scared?", 0),
        ("Which extract explains how bright lights can harm animals?", 3),
        ("Which extract describes a job that people used to do at night?", 2),
    ]),
)

# =============================================================== SET 3
READING[3] = dict(
    story=("The Hand-Me-Down Bike", [
        "When Sam’s cousin outgrew her bike, it was passed down to Sam. It was purple, with a rusty chain, a squeaky bell and a basket shaped like a flower. Sam stared at it in horror. Everyone at school rode sleek black mountain bikes with shiny gears.",
        "“It’s perfectly good,” said Mum. “It just needs some love.”",
        "Sam wheeled the bike into the garage and left it there for a week.",
        "On Saturday, Mr Novak from next door noticed the bike through the open garage door. Mr Novak had once raced bikes in Europe, and his garden shed was full of spare parts. “Ah,” he said, running a finger along the frame. “A classic. They don’t make frames this strong any more.”",
        "Together they spent the whole weekend working on it. Mr Novak showed Sam how to scrub the rust from the chain, how to oil the gears and how to tighten the brakes. They unscrewed the flower basket, and Sam sprayed the frame a deep shade of midnight blue.",
        "On Monday, Sam rode to school. The bike was not new, and it still squeaked a little going up hills. But when his friend Jun asked where he had bought it, Sam didn’t answer straight away. “I didn’t buy it,” he said at last, grinning. “I built it.”"], [
        Q("How did Sam feel when he first saw the bike?", "horrified", "excited", "curious", "grateful"),
        Q("Why did Sam leave the bike in the garage for a week?", "He did not want to ride it.", "It was raining all week.", "The bike could not be fixed.", "Mum told him not to ride it."),
        Q("When Mr Novak calls the bike “a classic”, he means it is", "old but very well made.", "a racing bike from Europe.", "a bike from a museum.", "the most expensive kind of bike."),
        Q("Why was Mr Novak a good person to help Sam?", "He had raced bikes and had lots of spare parts.", "He owned a bike shop.", "He was Sam’s cousin.", "He had a purple bike of his own."),
        Q("Which of these did Sam and Mr Novak <b>not</b> do?", "buy new gears", "scrub the rust off the chain", "tighten the brakes", "paint the frame"),
        Q("Why does Sam say, “I built it”?", "He is proud of the work he has put into the bike.", "He does not want Jun to buy the same bike.", "He made the whole bike from nothing.", "He has forgotten where it came from."),
    ]),
    cloze=("Beach Clean-Up", "On Saturday, our class (7) ________ to help clean up the local beach. We arrived early, each carrying a pair of gloves and a (8) ________ bag. At first the beach looked quite clean, but when we looked (9) ________, we found bottle tops, fishing line and hundreds of tiny pieces of plastic hidden in the seaweed. By lunchtime we had filled twenty bags! A (10) ________ from the council told us that plastic can (11) ________ in the ocean for hundreds of years. We all went home tired but (12) ________ that we had made a difference.", [
        ["volunteered", "volume", "valued", "vanished"],
        ["rubbish", "rubbery", "rugged", "rusty"],
        ["closer", "closed", "cloud", "clothes"],
        ["ranger", "range", "danger", "anger"],
        ["last", "lost", "least", "list"],
        ["proud", "prowl", "pride", "prove"],
    ]),
    poem=("Lost Property", [
        "In the lost property basket\nlives a jumper with no name,\na single sock, a lunchbox lid,\na half-completed game.",
        "There’s a hat that’s waited all year long\nfor someone to come back,\nand a lonely, muddy sneaker\nwith a split along its back.",
        "Sometimes I think they whisper\nwhen the school is dark and still:\n“Do you think they’ll ever miss us?”\n“Do you think they ever will?”"], [
        Q("What is the poem mostly about?", "things that have been left behind at school", "a game that was never finished", "children who have lost their way", "a basket of washing"),
        Q("“A hat that’s waited all year long” suggests that the hat", "has been in the basket for a long time.", "is brand new.", "belongs to the teacher.", "is waiting for winter."),
        Q("In the last verse, the poet imagines that the objects", "talk to each other.", "walk home.", "play games.", "fall asleep."),
        Q("Which words best describe the feeling of the last verse?", "sad and wondering", "angry and loud", "excited and happy", "scary and dangerous"),
        Q("The sneaker is described as “lonely” because", "its partner shoe is not with it.", "it is muddy.", "it has a split along its back.", "it is in a basket."),
    ]),
    gaps=("Antarctica", [
        "Antarctica is the coldest, windiest and driest continent on Earth. [20] Almost all of it is covered by a thick sheet of ice, which in some places is more than four kilometres deep.",
        "No people live in Antarctica all the time. [21] They study the weather, the ice and the animals, and most stay for only a few months.",
        "Although it is so cold, Antarctica is home to some amazing animals. [22] Emperor penguins huddle together in huge groups to keep warm through the long, dark winter.",
        "In winter, the sun does not rise at all for weeks. [23] This is why Antarctica is sometimes called the land of the midnight sun.",
        "Many countries have signed an agreement to protect Antarctica. [24]"], [
        "The lowest temperature ever recorded there was nearly minus 90 degrees Celsius.",
        "However, thousands of scientists visit research stations there every year.",
        "Seals, whales and several kinds of penguins live in or near its icy waters.",
        "In summer, the opposite happens, and the sun shines all day and all night.",
        "Mining is banned, and visitors must take all their rubbish home with them.",
        "The Sahara is the largest hot desert in the world."]),
    extracts=("Inventions", [
        "Grandma still remembers the day her family got their first television. “It was a wooden box with a tiny screen, and everything was in black and white,” she says. “The whole street came over to watch. We sat on the floor in our pyjamas, and nobody said a word for an hour.”",
        "No one knows exactly who invented the wheel, but the oldest wheels ever found are about 5500 years old. At first they were solid wooden discs used by potters. Later, people fixed wheels to carts, and suddenly heavy loads like grain and stone could be moved much further and faster than before.",
        "To make a cup telephone, push a pencil through the bottom of two paper cups. Thread a long piece of string through the holes and tie a knot inside each cup. Pull the string tight and speak into one cup while a friend listens with the other. Your voice makes the string shake, and the shaking carries the sound to your friend.",
        "In my opinion, the bicycle is the greatest invention of all time. It is cheap to buy, it keeps you fit, and it does not pollute the air like a car does. If more people rode bikes to work and school, our towns would be quieter, cleaner and healthier places to live."], [
        ("Which extract gives step-by-step instructions?", 2),
        ("Which extract shares a memory?", 0),
        ("Which extract gives the writer’s opinion?", 3),
        ("Which extract explains how an invention changed the way heavy things were moved?", 1),
        ("Which extract explains how sound can travel along a string?", 2),
        ("Which extract argues that something is good for the environment?", 3),
    ]),
)

# =============================================================== SET 4
READING[4] = dict(
    story=("Fog on the Mountain", [
        "The fog came down so quickly that one moment Ruby could see the whole valley spread out below her, and the next she could barely see her own boots.",
        "“Stay close,” called Uncle Ray. His voice sounded strangely flat, as if the fog were swallowing it.",
        "They had been walking for three hours, following the red markers painted on the rocks. Now the markers had disappeared into a grey blanket. Ruby felt a cold prickle run down her back.",
        "Uncle Ray stopped and took a small compass out of his pocket. “When you can’t see the path,” he said calmly, “you trust what you know.” He unfolded the map. The hut where they would spend the night was straight to the north, beside a stream.",
        "They walked slowly, checking the compass every few minutes. Ruby counted her steps so that she wouldn’t think about the cliffs she knew were somewhere nearby. After what felt like hours, she heard it: the gentle chatter of running water.",
        "“The stream!” she cried.",
        "Ten minutes later, the dark shape of the hut appeared through the mist. Inside, Uncle Ray lit the little gas stove, and Ruby wrapped her cold fingers around a mug of hot chocolate. “You did well,” he said. Ruby smiled. She had a feeling she would never forget how to use a compass."], [
        Q("How did the fog arrive?", "very suddenly", "slowly, over several hours", "after the sun had set", "only in the valley below"),
        Q("Uncle Ray’s voice “sounded strangely flat, as if the fog were swallowing it”. This tells us that", "the fog made sounds seem muffled.", "Uncle Ray had a sore throat.", "Uncle Ray was whispering on purpose.", "the fog was making a loud noise."),
        Q("When the markers disappeared, Ruby felt", "uneasy.", "bored.", "excited.", "annoyed."),
        Q("Why did Ruby count her steps?", "to keep her mind off the danger of the cliffs", "to measure how far the hut was", "because Uncle Ray asked her to", "to practise her counting"),
        Q("What told Ruby that they were close to the hut?", "the sound of the stream", "the red markers on the rocks", "the light from the gas stove", "the end of the fog"),
        Q("Which lesson does Ruby learn in the story?", "When you can’t see the way, rely on your tools and what you know.", "Never go walking in the mountains.", "Always walk faster when the weather turns bad.", "Hot chocolate is the best drink after a long walk."),
    ]),
    cloze=("Long Journeys", "Every year, millions of animals make long journeys called migrations. They usually travel to find food or a safe place to raise their (7) ________. Some of these journeys are truly (8) ________. The Arctic tern, a small seabird, flies from the Arctic to Antarctica and back again — a round (9) ________ of about 70 000 kilometres! Scientists are still not completely sure how migrating animals find their way. Many birds seem to use the sun and the stars, (10) ________ others may be able to sense the Earth’s magnetism. (11) ________ the huge distances, most animals arrive at the same places year (12) ________ year.", [
        ["young", "youth", "younger", "yawn"],
        ["amazing", "amazed", "amaze", "amazement"],
        ["trip", "trap", "tip", "trick"],
        ["while", "which", "whole", "whether"],
        ["Despite", "Because", "Unless", "Since"],
        ["after", "before", "under", "into"],
    ]),
    poem=("The Old Oak", [
        "The old oak stands at the end of the lane\nthrough sunshine and snowfall and summer rain.\nIts arms are crooked, its skin is rough,\nits roots dig deep where the ground is tough.",
        "The magpies gossip along its boughs,\nits shade is a gift to the farmer’s cows,\nand children climb and children swing\nand carve their names in a heart-shaped ring.",
        "It has seen a hundred winters through,\nand it could see a hundred more, it’s true —\nif no one comes with a saw one day\nto clear the old oak tree away."], [
        Q("“Its arms are crooked.” The tree’s “arms” are its", "branches.", "roots.", "leaves.", "rings."),
        Q("“Through sunshine and snowfall and summer rain” suggests that the tree", "has stood there through all kinds of weather.", "only grows in winter.", "needs a lot of water.", "is about to fall down."),
        Q("What are the magpies doing?", "chattering on the branches", "building a nest in the roots", "eating the farmer’s crops", "flying away for winter"),
        Q("How do the children use the tree?", "They climb it, swing on it and carve their names in it.", "They plant new trees beside it.", "They use its wood for a fire.", "They hide from the cows behind it."),
        Q("What worry does the poet share in the last verse?", "that someone might cut the tree down", "that the cows will damage the tree", "that the children will fall", "that the winters are getting colder"),
    ]),
    gaps=("Chocolate", [
        "Chocolate is made from the seeds of the cacao tree, which grows in hot, wet places near the equator. [20]",
        "The seeds, called cocoa beans, grow inside large pods that sprout straight from the tree’s trunk. [21] The beans are then left in the sun for about a week to dry.",
        "At the factory, the dried beans are roasted, which brings out their rich flavour. [22] This paste is mixed with sugar, and often milk, to make the chocolate we eat.",
        "Long ago, the Maya and Aztec peoples of Mexico and Central America made a bitter chocolate drink. [23] It was so precious that cocoa beans were even used as money.",
        "Today, people around the world eat millions of tonnes of chocolate every year. [24]"], [
        "These places include West Africa, where most of the world’s cacao is now grown.",
        "Farmers cut the pods open by hand and scoop out the beans.",
        "Next, the beans are crushed into a thick, dark paste.",
        "They flavoured it with chilli and did not add any sugar.",
        "Some chocolate makers now pay cacao farmers more, so that they can earn a fair living.",
        "Vanilla comes from the seed pod of a type of orchid."]),
    extracts=("Snow", [
        "When we drove around the last bend, I gasped. The whole mountain was white, as if someone had iced it like a giant cake. I jumped out of the car and the snow squeaked under my boots. I scooped some up and it melted in my hand, cold and soft. I had never seen snow before, and I had never seen anything so beautiful.",
        "Snowflakes begin high in the clouds as tiny drops of water that freeze around specks of dust. As they fall, more water freezes onto them, forming ice crystals with six sides. Each snowflake takes a slightly different path through the air, so each one grows into its own shape.",
        "To build a snowman, start by rolling a small snowball across the ground until it grows into a big ball for the body. Make a smaller ball for the head and lift it carefully on top. Add sticks for arms and stones for eyes. Remember to wear waterproof gloves — wet fingers can get dangerously cold very quickly!",
        "Before fridges were invented, some wealthy families kept their food cold in ice houses. In winter, workers cut blocks of ice from frozen lakes and packed them into deep underground rooms lined with straw. The straw stopped the ice from melting, so meat, butter and milk could be stored there well into summer."], [
        ("Which extract describes someone’s feelings when they see snow for the first time?", 0),
        ("Which extract explains how snowflakes form?", 1),
        ("Which extract tells you how to make something?", 2),
        ("Which extract describes how people kept food cold before fridges?", 3),
        ("Which extract includes a warning?", 2),
        ("Which extract compares the snow to food?", 0),
    ]),
)

# =============================================================== SET 5
READING[5] = dict(
    story=("The New Girl", [
        "On the first day of term, a new girl stood at the front of 3B, holding her schoolbag straps so tightly that her knuckles were white. “This is Amira,” said Mr Chen. “She has just moved here from Egypt.”",
        "Amira didn’t say a word all morning. At recess she sat alone on the bench near the library, watching the other children play handball.",
        "Lucy wanted to ask her to join in, but something stopped her. What if Amira didn’t know the rules? What if she said no?",
        "After lunch, Mr Chen asked everyone to draw a map of a place that was special to them. Lucy drew her grandparents’ farm. When she glanced across the table, she saw that Amira had drawn a wide river with tiny boats and palm trees along its banks. Beside it, she had written a word in beautiful curling letters that Lucy couldn’t read.",
        "“Is that a river?” Lucy whispered.",
        "Amira nodded. “The Nile,” she said softly. “My grandmother lives there. That word is her name.”",
        "“It looks like a painting,” said Lucy. “Could you write my name like that?”",
        "For the first time, Amira smiled. By home time, every person at their table had a name card written in Arabic, and the next morning Amira was the first person picked for handball."], [
        Q("Amira held her straps “so tightly that her knuckles were white”. This shows that she felt", "nervous.", "angry.", "cold.", "excited."),
        Q("Why didn’t Lucy ask Amira to play at recess?", "She was worried Amira might not know the rules or might say no.", "Lucy did not like handball.", "Mr Chen told her not to.", "Amira was reading in the library."),
        Q("What did Amira draw on her map?", "a river with boats and palm trees", "her grandparents’ farm", "the school library", "a handball court"),
        Q("What was the word that Amira wrote beside her drawing?", "her grandmother’s name", "the name of the river", "her own name", "Lucy’s name"),
        Q("What helped Amira begin to feel happier?", "Lucy showed real interest in her drawing and writing.", "Mr Chen gave her a prize.", "She was allowed to go home early.", "She won a game of handball."),
        Q("What does the last sentence suggest?", "Amira had started to make friends.", "Amira was the best handball player in the school.", "Lucy no longer wanted to play with Amira.", "Amira wanted to go back to Egypt."),
    ]),
    cloze=("A Thank-You Letter", "Dear Aunty Jo,<br>Thank you so much for the telescope you sent for my birthday. I have used it every clear night (7) ________ it arrived. Last week I saw the craters on the Moon so clearly that I felt I could almost (8) ________ them. Dad helped me find Saturn, and I could even see its (9) ________! I have started a notebook where I draw everything I see. My teacher was so (10) ________ by my drawings that she asked me to show them to the class. I’m saving up for a book about the planets so that I can learn (11) ________. I hope you can visit soon so that I can show you the stars (12) ________.<br>Love, Isla", [
        ["since", "until", "during", "while"],
        ["touch", "taught", "torch", "tough"],
        ["rings", "wings", "kings", "strings"],
        ["impressed", "impressive", "impress", "impression"],
        ["more", "mostly", "moreover", "majority"],
        ["myself", "herself", "itself", "himself"],
    ]),
    poem=("Moving Day", [
        "The boxes stand like soldiers\nin the hallway, stiff and tall,\nand pale squares mark the places\nwhere our pictures hung on the wall.",
        "My room has never echoed,\nbut it has an echo now;\nit bounces back my footsteps\nas if it’s asking how",
        "a home can just be emptied\nin a single afternoon,\nand whether another child will\nbe sleeping here by June."], [
        Q("The boxes in the hallway are compared to", "soldiers.", "pictures.", "footsteps.", "children."),
        Q("What are the “pale squares” on the wall?", "marks where pictures used to hang", "new paint", "windows", "patches of sunlight"),
        Q("Why does the room have an echo now?", "because it is empty", "because the walls are pale", "because it is a large room", "because the speaker is shouting"),
        Q("How does the speaker seem to feel about moving?", "sad and unsettled", "thrilled", "bored", "angry"),
        Q("What does the speaker wonder about at the end of the poem?", "whether another child will soon sleep in the room", "where the boxes will go", "who hung the pictures", "how many soldiers there are"),
    ]),
    gaps=("Ants", [
        "Ants are found almost everywhere on Earth, except in the very coldest places. [20] Scientists think there may be more than a million ants for every person on the planet!",
        "Ants live together in large groups called colonies. [21] Some colonies have only a few dozen ants, while others have millions.",
        "Each ant in a colony has a job. [22] Other workers build and repair the nest, look after the young, or defend the colony from enemies.",
        "Ants communicate with each other using chemicals called pheromones. [23] Other ants follow this invisible trail straight to the food.",
        "For their size, ants are incredibly strong. [24]"], [
        "There are more than 12 000 different kinds of ants.",
        "Each colony has at least one queen, whose job is to lay eggs.",
        "Many of the worker ants search for food.",
        "When an ant finds food, it leaves a scent trail on its way back to the nest.",
        "Some can carry objects that weigh fifty times as much as their own bodies.",
        "Spiders have eight legs, but ants have only six."]),
    extracts=("Trees", [
        "Halfway up the big fig tree, hidden by leaves as wide as dinner plates, was Noah’s tree house. It was only three planks and an old blanket, but from up there he could see over every roof in the street, and nobody could see him. It was the best place in the world for reading, thinking and eating biscuits.",
        "Trees take in carbon dioxide from the air and give out the oxygen we need to breathe. Every year, a tree trunk grows a new layer of wood, which shows up as a ring when the tree is cut down. By counting the rings, you can work out how old the tree was.",
        "For thousands of years, Aboriginal people carefully cut large pieces of bark from certain trees to make canoes, shields and containers. The trees were not killed, and they kept on growing. Today, the oval-shaped scars can still be seen on some very old trees, and these ‘scar trees’ are protected as important cultural sites.",
        "Join us for Tree Planting Day this Sunday at Hillside Park! Bring a hat, a water bottle and your family. We will provide the shovels, gloves and 500 seedlings. Every tree we plant will give shade and a home to birds for years to come. Come along — your community needs you!"], [
        ("Which extract explains how you can tell how old a tree is?", 1),
        ("Which extract describes a special hiding place?", 0),
        ("Which extract invites readers to take part in an event?", 3),
        ("Which extract describes how trees were used to make things long ago?", 2),
        ("Which extract mentions marks on trees that can still be seen today?", 2),
        ("Which extract explains how trees help the air we breathe?", 1),
    ]),
)
