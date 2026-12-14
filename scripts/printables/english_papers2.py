"""Content for Year 3 English practice papers 11-20 (all passages are original).

Same helpers and layout as english_papers.py (papers 1-10). Papers 11-20 are a
little harder: more inference questions, more text types (procedure, play
script, diary, discussion, poem) and some trickier grammar.
"""
from english_papers import B, L, M, S

PAPERS = {}

# ---------------------------------------------------------------- paper 11
PAPERS[11] = dict(
    passages=[
        ("The New Kid", [
            "On the first day of term, a new boy stood at the front of Room 7. He had a bright green backpack and his shoes were still shiny. “This is Arlo,” said Ms Kemp. “He has just moved here from Darwin.”",
            "Arlo didn’t smile. He stared at the floor while everyone looked at him. At recess he sat alone on the bench near the bubblers, eating his apple in tiny bites.",
            "Noah watched him from the handball court. He remembered his own first day at this school, two years ago, when he hadn’t known a single person. His stomach had felt like a knot all day.",
            "Noah picked up the ball and walked over to the bench. “We need one more player,” he said. “Do you know how to play handball?”",
            "Arlo shrugged. “A bit.”",
            "It turned out that “a bit” meant Arlo was the best handball player Noah had ever seen. By the end of recess, he had reached King square, and everyone was cheering. For the first time all day, Arlo grinned.",
            "“Same time tomorrow?” asked Noah.",
            "“Definitely,” said Arlo."], [
            M("Where did Arlo move from?", ["Room 7", "Darwin", "the handball court", "Ms Kemp’s house"], 1),
            M("Why did Noah go over to Arlo?", ["Ms Kemp told him to.", "He wanted Arlo’s apple.", "He remembered how it felt to be new.", "Arlo asked him to play."], 2, "he remembered his own first day"),
            M("“His stomach had felt like a knot” means Noah had felt", ["hungry.", "nervous.", "sick from lunch.", "excited."], 1),
            M("When Arlo said he could play “a bit”, he was", ["telling a lie to be mean.", "being modest — he was really very good.", "asking for help.", "saying he didn’t want to play."], 1, "modest = not showing off"),
            B("Which word in the story tells you that Arlo was happy at the end?", "grinned", "also accept “Definitely”"),
            L("How do you think Arlo felt at the <b>start</b> of the day? Give a clue from the story.", "Shy / nervous / lonely — he didn’t smile, stared at the floor, sat alone.", "1 mark: a feeling + a clue from the text")]),
        ("The Platypus", [
            "The platypus is one of the strangest animals in the world. It has a bill like a duck, a flat tail like a beaver, webbed feet like an otter and thick brown fur. When scientists in England first saw a platypus skin over 200 years ago, some of them thought it was a trick!",
            "Platypuses live only in eastern Australia, in rivers, creeks and lakes. They spend most of the day resting in burrows that they dig into the riverbank, and come out at dawn and dusk to feed.",
            "A platypus hunts underwater for worms, insect larvae and freshwater shrimp. When it dives, it closes its eyes, ears and nose. So how does it find its food? Its soft, rubbery bill can sense the tiny electric signals made by moving animals. The platypus sweeps its bill from side to side, like a metal detector, until it finds a meal.",
            "The platypus is one of only a few mammals in the world that lay eggs. The mother lays one or two small eggs in her burrow and curls around them to keep them warm. When the babies hatch, she feeds them milk.",
            "Male platypuses have a sharp spur on each back leg. The spur has venom in it, which can cause a very painful sting. So if you ever see a platypus in the wild, look but don’t touch!"], [
            M("Why did some scientists think the platypus was a trick?", ["It was very small.", "It looked like parts of different animals joined together.", "It could change colour.", "It was found in England."], 1),
            M("When does a platypus come out to feed?", ["only at midday", "in the middle of the night", "at dawn and dusk", "only in winter"], 2),
            L("A platypus closes its eyes underwater. How does it find food?", "Its bill senses the tiny electric signals made by moving animals.", "accept “it uses its bill like a metal detector”"),
            M("The writer compares the platypus’s bill to", ["a beaver’s tail.", "a duck’s foot.", "a metal detector.", "a shrimp."], 2),
            M("What makes the platypus unusual for a mammal?", ["It has fur.", "It feeds its babies milk.", "It lays eggs.", "It lives in Australia."], 2),
            M("Why does the writer say “look but don’t touch”?", ["The platypus might run away.", "Male platypuses can give a painful sting.", "The platypus is very shy.", "Its fur is dirty."], 1)]),
    ],
    spelling=[S("The new boy was very [quite] at first.", "quiet"), S("It was a big [suprise] when he won.", "surprise"),
              S("We played a [diffrent] game at recess.", "different"), S("Everyone was [cheerring] loudly.", "cheering"),
              S("The [anamal] has a bill like a duck.", "animal"), S("It sleeps in a [buro] by the river.", "burrow")],
    grammar=[
        M("Which word is a <b>noun</b> (naming word)? &nbsp;<i>The shy boy sat quietly on the bench.</i>", ["shy", "sat", "quietly", "bench"], 3),
        M("Which word correctly completes the sentence? &nbsp;<i>Each of the children ____ a backpack.</i>", ["have", "has", "having", "are"], 1, "“each” means one at a time, so use “has”"),
        B("Write the correct form of <b>dig</b>. &nbsp;<i>Last night the platypus</i> {box} <i>a new burrow.</i>", "dug"),
        M("Which sentence uses commas correctly?", ["A platypus eats worms, shrimp, and, larvae.", "A platypus eats worms shrimp, and larvae.", "A platypus eats worms, shrimp and larvae.", "A platypus, eats worms shrimp and larvae."], 2),
        B("One wolf, two {box}", "wolves"),
        M("Which word means the <b>opposite</b> of <b>strange</b>?", ["odd", "ordinary", "weird", "unusual"], 1),
        M("Which word is an <b>adverb</b> (tells <i>how</i>)? &nbsp;<i>Arlo ate his apple slowly.</i>", ["Arlo", "ate", "apple", "slowly"], 3),
        M("Which sentence is correct?", ["Noah and me played handball.", "Me and Noah played handball.", "Noah and I played handball.", "Noah and myself played handball."], 2, "take away “Noah and”: “I played” sounds right")],
    challenge=[
        B("<b>duck</b> is to <b>duckling</b> as <b>frog</b> is to {box}", "tadpole", "baby animals"),
        B("Which word is the <b>odd one out</b>? &nbsp;river &nbsp; creek &nbsp; lake &nbsp; mountain {box}", "mountain", "the others hold water"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___book &nbsp;&nbsp; ___writing &nbsp;&nbsp; ___shake &nbsp;&nbsp; {box}</div>", "hand", "handbook, handwriting, handshake"),
        B("Add <b>one letter</b> to the front of <b>RAIN</b> to make something that runs on tracks. {box}", "TRAIN"),
        M("“To break the ice” means", ["to smash a frozen pond.", "to get people talking and feeling relaxed.", "to make a drink cold.", "to be rude to someone."], 1),
        L("Write a sentence about Arlo that uses the word <b>because</b>.", "e.g. Arlo was lonely because he was new at the school.", "1 mark: a sensible sentence with because, capital letter and full stop")],
)

# ---------------------------------------------------------------- paper 12
PAPERS[12] = dict(
    passages=[
        ("Nonna’s Secret Recipe", [
            "Every Sunday, Ava’s Nonna made her famous tomato sauce. The whole street could smell it bubbling away. People said it was the best sauce in the world, but Nonna would never tell anyone the recipe.",
            "“It’s a secret,” she always said, tapping her nose.",
            "One Sunday, Nonna hurt her wrist and couldn’t stir the big pot. “Ava,” she said, “today you will be my hands.”",
            "Ava chopped the onions, even though they made her eyes stream. She crushed the garlic and poured in the tomatoes. Nonna sat on a stool and told her what to do next. “A pinch of salt. Now a handful of basil. Now stir — slowly, slowly.”",
            "After two hours, Nonna dipped a spoon into the sauce and tasted it. She closed her eyes for a long time. Ava held her breath.",
            "“Perfect,” said Nonna at last. Then she leaned close and whispered the secret ingredient in Ava’s ear.",
            "Ava smiled. She has never told anyone what it is — not even me."], [
            M("What did Nonna make every Sunday?", ["pizza", "tomato sauce", "garlic bread", "basil soup"], 1),
            M("Why did Ava have to cook the sauce?", ["Nonna was too busy.", "Nonna had hurt her wrist.", "Nonna was not at home.", "Ava wanted to learn a secret."], 1),
            M("What made Ava’s eyes stream?", ["the garlic", "the basil", "the onions", "the hot steam"], 2),
            M("“Today you will be my hands” means", ["Ava would do the work while Nonna told her what to do.", "Ava would hold Nonna’s hands.", "Nonna would wear gloves.", "Ava would wash her hands."], 0),
            M("Why did Ava “hold her breath”?", ["The sauce smelt bad.", "She was waiting nervously to hear what Nonna thought.", "She was underwater.", "She was trying not to cry."], 1),
            L("Who do you think is telling this story? Use a clue from the last line.", "Someone who knows Ava (e.g. a friend or family member) — “not even me” shows the narrator is a different person who Ava didn’t tell.", "1 mark: a person other than Ava or Nonna + the clue “not even me”")]),
        ("How to Grow a Bean in a Jar", [
            "<b>You will need:</b> a clean glass jar, some paper towel, water, and 2 or 3 dried beans.",
            "<b>Steps</b>",
            "1. Fold the paper towel and push it into the jar so that it presses against the glass all the way around.",
            "2. Slide the beans down between the paper towel and the glass, about halfway down the jar. You should be able to see them from the outside.",
            "3. Pour a little water into the bottom of the jar. The paper towel will soak it up. It should be damp, but not floating in water.",
            "4. Put the jar in a warm place where it gets some light, such as a windowsill.",
            "5. Check your jar every day. Add a few drops of water if the paper towel starts to dry out.",
            "<b>What will happen?</b> After 3 to 5 days, a root will poke out of each bean and grow downwards. A few days later, a green shoot will grow upwards towards the light. When the shoot has leaves, you can plant your bean in a pot of soil."], [
            M("What is the <b>purpose</b> of this text?", ["to tell a story about beans", "to explain how to do something", "to persuade you to eat beans", "to describe a garden"], 1),
            M("Why should the beans be put between the paper towel and the glass?", ["so they stay dry", "so you can see them grow", "so they don’t get any light", "so the jar looks pretty"], 1),
            M("What should you do if the paper towel dries out?", ["start again with new beans", "put the jar in the fridge", "add a few drops of water", "fill the jar to the top"], 2),
            M("Which grows <b>first</b>?", ["the leaves", "the shoot", "the root", "the flowers"], 2),
            B("Which direction does the shoot grow?", "upwards (towards the light)", wide=True),
            M("In step 3, the word <b>damp</b> means", ["very dry.", "a little bit wet.", "hot.", "dirty."], 1)]),
    ],
    spelling=[S("Nonna makes the best [sorce] in the world.", "sauce"), S("I can [smel] the onions cooking.", "smell"),
              S("Nonna showed me how to crush the [garlick].", "garlic"), S("She [whisperd] the secret to me.", "whispered"),
              S("Put the jar on the [windosill].", "windowsill"), S("Check your jar [evry] day.", "every")],
    grammar=[
        M("Which word is a <b>verb</b>? &nbsp;<i>Ava stirred the big pot slowly.</i>", ["Ava", "stirred", "big", "slowly"], 1),
        M("Instructions often start with a bossy verb. Which sentence is an <b>instruction</b>?", ["The beans are small.", "Pour water into the jar.", "I like growing beans.", "Is the jar clean?"], 1),
        B("Write the correct form of <b>grow</b>. &nbsp;<i>Last week my bean</i> {box} <i>a long root.</i>", "grew"),
        M("Which sentence has the <b>speech marks</b> in the right place?", ["“It’s a secret, she said.”", "“It’s a secret,” she said.", "It’s a secret, “she said.”", "“It’s a secret” she said”."], 1),
        B("One leaf, two {box}", "leaves"),
        M("Which word means the <b>same</b> as <b>famous</b>?", ["well-known", "secret", "delicious", "boring"], 0),
        M("Which word fits? &nbsp;<i>The sauce was ____ hot to eat straight away.</i>", ["to", "too", "two", "tow"], 1, "too = more than you want; to = towards; two = 2"),
        M("Which word is the <b>past tense</b> of <b>taste</b>?", ["tasted", "tasting", "tastes", "taste"], 0)],
    challenge=[
        B("<b>seed</b> is to <b>plant</b> as <b>egg</b> is to {box}", "chicken (or bird)", "what it grows into; accept any animal that hatches from an egg"),
        B("Which word is the <b>odd one out</b>? &nbsp;stir &nbsp; chop &nbsp; crush &nbsp; onion {box}", "onion", "the others are cooking actions (verbs)"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___room &nbsp;&nbsp; ___time &nbsp;&nbsp; ___side &nbsp;&nbsp; {box}</div>", "bed", "bedroom, bedtime, bedside"),
        B("Swap the letters of <b>LEMON</b> around to make a fruit you might eat in summer. {box}", "MELON"),
        M("“Too many cooks spoil the broth” means", ["cooks are bad at making soup.", "when too many people try to do one job, it can go wrong.", "you need lots of cooks for a big meal.", "soup is better with lots of salt."], 1),
        L("Write the first step of instructions for making a sandwich. Start with a bossy verb.", "e.g. Take two slices of bread.", "1 mark: starts with a command verb, capital letter and full stop")],
)

# ---------------------------------------------------------------- paper 13
PAPERS[13] = dict(
    passages=[
        ("The Dragon Who Was Afraid of the Dark", [
            "High in the Misty Mountains lived a young dragon called Ember. Ember could breathe fire, fly faster than an eagle and lift a boulder with one claw. But Ember had a secret. Ember was afraid of the dark.",
            "Every evening, when the sun slipped behind the mountains, Ember crept into the deepest part of the cave and hid under a wing. The other dragons laughed. “A dragon scared of the dark? Whoever heard of such a thing!”",
            "One night, a little mountain goat came bleating to the cave. “Please help!” she cried. “My kid has fallen onto a ledge, and I can’t see where he is!”",
            "Ember’s knees shook. Outside, the night was as black as ink. But Ember thought of the little goat, alone and frightened on the cliff.",
            "Ember took a deep breath and stepped out of the cave. Then Ember had an idea. With a soft puff, Ember breathed a small flame — just enough to light the way. The dark pulled back like a curtain.",
            "Ember found the kid on the ledge and carried him gently back to his mother. From that night on, Ember was never afraid of the dark again. After all, Ember had been carrying a light the whole time."], [
            M("Where did Ember live?", ["in a forest", "in the Misty Mountains", "under the sea", "in a castle"], 1),
            M("Which of these could Ember <b>not</b> do at the start of the story?", ["breathe fire", "fly fast", "lift a boulder", "go out in the dark"], 3),
            M("“The night was as black as ink” tells us that the night was", ["very dark.", "very cold.", "very quiet.", "very wet."], 0),
            M("Why did Ember go out into the dark?", ["to prove the other dragons wrong", "to help the goat find her kid", "to look for food", "to practise flying"], 1),
            B("In this story, a <b>kid</b> is", "a baby goat", "the meaning used in the story", True),
            L("What does the last sentence mean? “Ember had been carrying a light the whole time.”", "Ember could always make light with its own fire, so it never needed to be afraid.", "1 mark: links the light to Ember’s fire / flame")]),
        ("Why Our Class Should Have a Pet", [
            "I strongly believe that every Year 3 class should have a class pet, such as a guinea pig or some goldfish.",
            "Firstly, looking after a pet teaches responsibility. Each week, two students could be pet monitors. They would feed the pet, give it fresh water and help clean its home. This would show us that animals depend on us.",
            "Secondly, pets are calming. Many people feel happier and more relaxed when they stroke an animal or watch fish swimming. A class pet could help students who feel worried or upset.",
            "Thirdly, a class pet would help us learn. We could measure how much it eats, write reports about it and read books about how to care for it.",
            "Some people say that pets are too messy or that nobody will look after them in the holidays. However, families could take turns to mind the pet at home, and a roster would keep the cage clean.",
            "In conclusion, a class pet would make our class more responsible, calmer and smarter. Please let us have one!"], [
            M("What is the writer trying to do?", ["tell a story about a guinea pig", "persuade the reader that classes should have a pet", "explain how to clean a cage", "describe a goldfish"], 1),
            B("How many students would be pet monitors each week?", "two (2)"),
            M("Which word does the writer use to begin the <b>second</b> reason?", ["Firstly", "Secondly", "Thirdly", "However"], 1),
            M("Which reason is about <b>feelings</b>?", ["Pets teach responsibility.", "Pets are calming.", "Pets help us learn to measure.", "Pets need fresh water."], 1),
            L("Some people think nobody will look after the pet in the holidays. What is the writer’s answer to this?", "Families could take turns to mind the pet at home.", ""),
            M("The word <b>roster</b> means", ["a type of cage.", "a list showing whose turn it is.", "a male chicken.", "a pet shop."], 1, "a rooster is the chicken!")]),
    ],
    spelling=[S("The dragon lived in a dark [cayve].", "cave"), S("Ember was [afrade] of the dark.", "afraid"),
              S("The goat was all [alown] on the cliff.", "alone"), S("We should have a class pet [becuase] it is fun.", "because"),
              S("Pets make people feel [hapier].", "happier"), S("The fish swam [aroud] the tank.", "around")],
    grammar=[
        M("Which word is an <b>adjective</b>? &nbsp;<i>A young dragon lived in the mountains.</i>", ["young", "dragon", "lived", "mountains"], 0),
        M("Which word correctly completes the sentence? &nbsp;<i>The dragons ____ laughing at Ember.</i>", ["was", "were", "is", "be"], 1),
        B("Write the correct form of <b>fly</b>. &nbsp;<i>Last night Ember</i> {box} <i>over the cliff.</i>", "flew"),
        M("Which joining word best fits? &nbsp;<i>Ember was scared, ____ Ember still went outside.</i>", ["because", "so", "but", "or"], 2),
        B("Write the plural: one cliff, two {box}", "cliffs"),
        M("Which word means the <b>opposite</b> of <b>calm</b>?", ["peaceful", "quiet", "upset", "relaxed"], 2),
        M("Which sentence is a <b>command</b>?", ["The pet is fluffy.", "Feed the guinea pig.", "Is the pet hungry?", "What a cute pet!"], 1),
        M("Which word in this sentence is a <b>pronoun</b>? &nbsp;<i>The goat said that she needed help.</i>", ["goat", "said", "she", "help"], 2)],
    challenge=[
        B("<b>bird</b> is to <b>flock</b> as <b>fish</b> is to {box}", "school (or shoal)", "group names"),
        B("Which word is the <b>odd one out</b>? &nbsp;dragon &nbsp; unicorn &nbsp; giraffe &nbsp; mermaid {box}", "giraffe", "the others are imaginary creatures"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___work &nbsp;&nbsp; ___fly &nbsp;&nbsp; ___place &nbsp;&nbsp; {box}</div>", "fire", "firework, firefly, fireplace"),
        B("Change <b>one letter</b> in <b>DARK</b> to make a place with swings and slides. {box}", "PARK"),
        M("“To be a chicken” means", ["to be brave.", "to be scared.", "to be hungry.", "to be noisy."], 1),
        L("Write one more reason why a class should have a pet. Start with <b>Also,</b>", "e.g. Also, a pet would make our classroom more fun.", "1 mark: sensible reason, starts with “Also,” and ends with a full stop")],
)

# ---------------------------------------------------------------- paper 14
PAPERS[14] = dict(
    passages=[
        ("The Wind <small style=\"font-weight:400\">(a poem)</small>", [
            "<div class=\"poem\">I cannot see the wind at all,<br>But I can hear it play.<br>It rattles at the garden gate<br>And whistles through the day.</div>",
            "<div class=\"poem\">It tugs the washing on the line<br>And chases leaves along,<br>It hums inside the chimney pot<br>A low and spooky song.</div>",
            "<div class=\"poem\">It snatched my hat right off my head<br>And tossed it in a tree,<br>Then rushed away across the hill<br>As cheeky as can be.</div>",
            "<div class=\"poem\">At night it settles soft and still,<br>It whispers by my bed,<br>“Goodnight, goodnight,” it seems to say —<br>Or was that Dad instead?</div>"], [
            M("How does the poet know the wind is there?", ["by seeing it", "by hearing it and seeing what it does", "by smelling it", "by tasting it"], 1),
            M("Which two words from the poem <b>rhyme</b>?", ["play / day", "gate / line", "hat / hill", "soft / still"], 0),
            M("In the poem, the wind is written about as if it were", ["a machine.", "a person who can play, hum and whisper.", "a type of bird.", "a song on the radio."], 1, "this is called personification"),
            M("What happened to the poet’s hat?", ["It fell in a puddle.", "The wind blew it into a tree.", "Dad took it.", "It went up the chimney."], 1),
            B("Write the word from verse 3 that describes the wind as a little bit naughty.", "cheeky"),
            L("Read the last line. Why might the poet not be sure who said “Goodnight”?", "The wind is so quiet and soft at night that it sounds like Dad whispering goodnight.", "1 mark: wind’s soft sound is like a person / Dad")]),
        ("Antarctica", [
            "Antarctica is the continent at the very bottom of the world. It is the coldest, windiest and driest continent on Earth. Almost all of it is covered by a thick sheet of ice. In some places, the ice is more than 4 kilometres deep!",
            "The coldest temperature ever measured on Earth was recorded in Antarctica: minus 89 degrees Celsius. That is about 90 degrees colder than the water in your freezer at home.",
            "Even though it is covered in ice, Antarctica is called a desert because very little snow or rain falls there each year.",
            "No people live in Antarctica all the time. Scientists visit and stay in research stations to study the ice, the weather and the animals. Australia has three research stations there.",
            "Penguins, seals and seabirds live around the coast, where they can find fish and krill in the icy sea. Emperor penguins are the largest penguins. The fathers keep their eggs warm on their feet through the long, dark winter.",
            "In summer, the sun does not set at all for weeks. In winter, it stays dark for weeks."], [
            M("Where is Antarctica?", ["at the very top of the world", "in the middle of Australia", "at the very bottom of the world", "next to the equator"], 2),
            M("Why is Antarctica called a desert?", ["It is very hot.", "It has lots of sand.", "Very little snow or rain falls there.", "Nobody lives there."], 2),
            B("How many research stations does Australia have in Antarctica?", "three (3)"),
            M("Why do penguins and seals live near the coast?", ["It is warmer inland.", "They can find fish and krill in the sea.", "The scientists feed them.", "There is no ice there."], 1),
            M("Which emperor penguin keeps the egg warm in winter?", ["the mother", "the father", "the chick", "a scientist"], 1),
            M("Which sentence is an <b>opinion</b>, not a fact?", ["Antarctica is the windiest continent.", "Australia has three research stations there.", "Antarctica is the most beautiful place on Earth.", "Penguins live around the coast."], 2, "a fact can be checked; an opinion is what someone thinks")]),
    ],
    spelling=[S("The wind [wissles] through the trees.", "whistles"), S("It blew my hat into a [tre].", "tree"),
              S("Antarctica is very [codl] and windy.", "cold"), S("The [sientists] study the ice.", "scientists"),
              S("Penguins eat fish and [krell].", "krill"), S("The [tempature] can be minus 89 degrees.", "temperature")],
    grammar=[
        M("Which word is a <b>verb</b>? &nbsp;<i>The wind tossed my hat into a tree.</i>", ["wind", "tossed", "hat", "tree"], 1),
        M("Which word correctly completes the sentence? &nbsp;<i>Antarctica is the ____ continent on Earth.</i>", ["cold", "colder", "coldest", "more cold"], 2),
        B("Write the correct form of <b>blow</b>. &nbsp;<i>Yesterday the wind</i> {box} <i>all day.</i>", "blew"),
        M("Which sentence needs an <b>exclamation mark</b>?", ["The ice is thick", "Watch out for the seal", "Penguins eat fish", "It is winter"], 1),
        B("One penguin, two {box}; &nbsp; one wish, two {box}", "penguins; wishes", "both needed"),
        M("Which word means the <b>same</b> as <b>snatched</b>?", ["grabbed", "gave", "dropped", "found"], 0),
        M("Which word should have a capital letter? &nbsp;<i>the scientists flew from hobart to antarctica.</i>", ["only “the”", "“the”, “hobart” and “antarctica”", "only “hobart”", "“scientists” and “flew”"], 1),
        M("Which word has the prefix that means <b>not</b>?", ["unhappy", "under", "uncle", "until"], 0, "un- + happy")],
    challenge=[
        B("<b>chick</b> is to <b>penguin</b> as <b>pup</b> is to {box}", "seal (or dog)", "baby animals; seal fits the text"),
        B("Which word is the <b>odd one out</b>? &nbsp;breeze &nbsp; gale &nbsp; puddle &nbsp; gust {box}", "puddle", "the others are kinds of wind"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___mill &nbsp;&nbsp; ___screen &nbsp;&nbsp; ___sock &nbsp;&nbsp; {box}</div>", "wind", "windmill, windscreen, windsock"),
        B("Swap the letters of <b>LEAF</b> around to make a tiny insect that jumps. {box}", "FLEA"),
        M("“As cool as a cucumber” means", ["very cold.", "calm and relaxed.", "green.", "hungry."], 1),
        L("Write a sentence that describes the wind as if it were a person.", "e.g. The wind sang a song through the trees.", "1 mark: wind does something a person does")],
)

# ---------------------------------------------------------------- paper 15
PAPERS[15] = dict(
    passages=[
        ("Lost at the Show", [
            "The Easter Show was enormous. There were rides that spun upside down, stalls selling fairy floss and a giant pavilion full of cows, sheep and chickens. Sam held tightly to Dad’s hand as they squeezed through the crowd.",
            "They stopped to watch the wood-chopping. When the last log split in two, everyone clapped. Sam clapped too, letting go of Dad’s hand. When he turned around, Dad was gone.",
            "Sam’s mouth went dry. All he could see were legs, prams and showbags. He wanted to run and look everywhere, but then he remembered what Dad had told him in the car: “If you get lost, stay where you are and find someone in a uniform.”",
            "Sam looked around. Near the entrance to the arena stood a woman in a bright yellow vest with a walkie-talkie. He walked straight up to her.",
            "“Excuse me,” he said, as bravely as he could. “I’ve lost my dad. His name is Tom Nguyen and he’s wearing a blue cap.”",
            "The woman smiled and spoke into her walkie-talkie. Less than five minutes later, Dad came hurrying towards them, his cap in his hand.",
            "“You did exactly the right thing,” Dad said, hugging him. “Now, how about some fairy floss?”"], [
            M("Where were Sam and Dad?", ["at the beach", "at the Easter Show", "at the zoo", "at school"], 1),
            M("What was Sam doing when he lost Dad?", ["buying fairy floss", "going on a ride", "clapping at the wood-chopping", "looking at the cows"], 2),
            M("“Sam’s mouth went dry” shows that he felt", ["thirsty.", "frightened.", "bored.", "excited."], 1),
            L("What two things had Dad told Sam to do if he got lost?", "Stay where you are, and find someone in a uniform.", "both parts needed for the mark"),
            M("Why did Sam choose to talk to the woman in the yellow vest?", ["She was selling fairy floss.", "She was wearing a uniform, so she worked at the show.", "She was his teacher.", "She was standing near the rides."], 1),
            M("Which word best describes Sam in this story?", ["careless", "sensible", "rude", "lazy"], 1)]),
        ("The Sydney Harbour Bridge", [
            "The Sydney Harbour Bridge is one of the most famous bridges in the world. It carries cars, trains, bikes and people across Sydney Harbour, from the city to the North Shore.",
            "Before the bridge was built, people had to cross the harbour by ferry or travel a long way around by road. Building the bridge took about eight years, and around 1400 workers helped.",
            "The bridge is made of steel. Its huge arch was built from both sides of the harbour at the same time. The two halves slowly reached out over the water until they finally joined in the middle. The steel pieces are held together by about six million rivets — metal pins that were hammered in by hand.",
            "The bridge was opened on 19 March 1932. Just before the Premier of New South Wales could cut the ribbon, a man on a horse rode up and slashed it with a sword! The ribbon was quickly tied back together so the Premier could cut it properly.",
            "Because of its shape, Sydney people gave the bridge a nickname: “the Coathanger”. Today, visitors can even climb to the top of the arch, 134 metres above the water."], [
            M("How did people cross the harbour <b>before</b> the bridge was built?", ["by train", "by ferry or a long road trip", "by plane", "by swimming"], 1),
            B("What is the bridge mostly made of?", "steel"),
            M("What are <b>rivets</b>?", ["workers on the bridge", "metal pins that hold the steel together", "cars that cross the bridge", "ropes for climbing"], 1),
            M("What surprising thing happened at the opening?", ["The bridge fell down.", "A man on a horse cut the ribbon with a sword.", "It rained all day.", "The Premier forgot the scissors."], 1),
            M("Why is the bridge called “the Coathanger”?", ["Workers hung their coats on it.", "It is shaped like a coathanger.", "It was built by a coat maker.", "It is very old."], 1),
            B("In what year was the bridge opened?", "1932")]),
    ],
    spelling=[S("The show was [enormus].", "enormous"), S("We bought a [showbagg] each.", "showbag"),
              S("Dad was [waring] a blue cap.", "wearing"), S("The bridge took eight [yeers] to build.", "years"),
              S("A man rode up on a [hors].", "horse"), S("The bridge is very [famus].", "famous")],
    grammar=[
        M("Which word is an <b>adverb</b>? &nbsp;<i>Sam walked bravely up to the woman.</i>", ["Sam", "walked", "bravely", "woman"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>The workers ____ the bridge in 1932.</i>", ["finish", "finishes", "finished", "finishing"], 2),
        B("Write the correct form of <b>ride</b>. &nbsp;<i>A man</i> {box} <i>up on a horse.</i>", "rode"),
        M("Which sentence uses an apostrophe correctly?", ["Sams dad wore a cap.", "Sam’s dad wore a cap.", "Sams’ dad wore a cap.", "Sam’s dad wore a cap’."], 1),
        B("One bus, two {box}", "buses"),
        M("Which word means the <b>opposite</b> of <b>enormous</b>?", ["huge", "giant", "tiny", "wide"], 2),
        M("Which joining word fits best? &nbsp;<i>Sam stayed where he was ____ Dad had told him to.</i>", ["but", "because", "or", "until"], 1),
        M("Which is the <b>best</b> way to write the date?", ["19 march 1932", "19 March 1932", "19 March, 1932.", "19 MARCH 1932"], 1)],
    challenge=[
        B("<b>car</b> is to <b>road</b> as <b>train</b> is to {box}", "track (or rails / railway)", ""),
        B("Which word is the <b>odd one out</b>? &nbsp;bridge &nbsp; tunnel &nbsp; ferry &nbsp; wombat {box}", "wombat", "the others help people cross or travel"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___mate &nbsp;&nbsp; ___yard &nbsp;&nbsp; ___wreck &nbsp;&nbsp; {box}</div>", "ship", "shipmate, shipyard, shipwreck"),
        B("Change <b>one letter</b> in <b>LOST</b> to make a word meaning the opposite of <b>least</b>. {box}", "MOST"),
        M("“To lend someone a hand” means", ["to help them.", "to shake hands.", "to give them a glove.", "to hold their hand."], 0),
        L("Sam was lost. Write what <b>you</b> should do if you get lost in a big crowd.", "e.g. Stay where I am and ask someone in a uniform for help.", "1 mark: sensible safe action written as a sentence")],
)

# ---------------------------------------------------------------- paper 16
PAPERS[16] = dict(
    passages=[
        ("The Missing Sandwich <small style=\"font-weight:400\">(a play)</small>", [
            "<i>Characters: MUM, LILY, JACK (Lily’s brother), and ROCKET (the dog, who does not speak).</i>",
            "<i>[The kitchen. A plate covered in crumbs sits on the table.]</i>",
            "<b>LILY:</b> <i>(shouting)</i> Mum! Somebody ate my sandwich!",
            "<b>MUM:</b> Your cheese and tomato sandwich? I put it on the table five minutes ago.",
            "<b>LILY:</b> Well, now there are only crumbs.",
            "<b>JACK:</b> <i>(walking in, licking his fingers)</i> What’s all the noise about?",
            "<b>LILY:</b> <i>(pointing at him)</i> You! You ate my sandwich!",
            "<b>JACK:</b> I did not! I’ve been eating an orange in the garden. Look! <i>(He holds up some orange peel.)</i>",
            "<b>MUM:</b> Hmm. Then who could it be?",
            "<i>[Everyone slowly turns to look at Rocket, who is lying under the table. There is a piece of tomato on his nose.]</i>",
            "<b>LILY:</b> <i>(laughing)</i> Rocket! You little thief!",
            "<b>MUM:</b> Well, I think we’ve solved the mystery. Come on, Lily, I’ll make you another one.",
            "<b>JACK:</b> Make that two. Detective work makes me hungry!"], [
            M("What kind of text is this?", ["a letter", "a poem", "a play script", "a report"], 2),
            M("Why did Lily think Jack ate her sandwich?", ["He had crumbs on his shirt.", "He came in licking his fingers.", "He was holding the plate.", "Mum told her he did."], 1),
            L("How did Jack show that he did not eat the sandwich?", "He held up the orange peel to show he had been eating an orange.", ""),
            B("What clue showed that Rocket ate the sandwich?", "a piece of tomato on his nose", "", True),
            M("In a play, the words in brackets, like <i>(pointing at him)</i>, tell the actors", ["what to say.", "how to act or what to do.", "when the play ends.", "who wrote the play."], 1),
            M("When Jack says “Make that two”, he means", ["he wants a sandwich too.", "there are two dogs.", "he ate two oranges.", "Lily should count to two."], 0)]),
        ("Wombats", [
            "Wombats are chunky Australian animals with short, strong legs, small eyes and a big, square nose. They are marsupials, which means the mother carries her baby in a pouch.",
            "A wombat’s pouch is unusual because it faces backwards, towards the mother’s back legs. Wombats are excellent diggers, and a backwards pouch stops dirt from getting in when the mother is digging.",
            "Wombats live in burrows. A burrow can have many tunnels and rooms, and some are more than 20 metres long. Wombats are nocturnal, so they sleep in their burrows during the day and come out at night to eat grasses and roots.",
            "If a wombat is chased by a predator, it dives head-first into its burrow. Its bottom is covered by a very tough plate of skin and bone, so it blocks the tunnel like a hard door. The predator cannot get past.",
            "Wombats are also famous for something funny: their poo comes out in the shape of little cubes! Wombats leave the cubes on rocks and logs to mark their home area. Because they are square, they don’t roll away.",
            "Wombats may look slow, but they can run at up to 40 kilometres an hour — faster than most people!"], [
            M("Wombats are marsupials. This means", ["they eat grass.", "the mother carries her baby in a pouch.", "they live in burrows.", "they are very fast."], 1),
            M("Why does a wombat’s pouch face backwards?", ["so the baby can see out", "so dirt does not get in when the mother digs", "so the baby stays cool", "so the mother can run faster"], 1),
            M("The word <b>nocturnal</b> means", ["active at night.", "good at digging.", "very heavy.", "eats only grass."], 0),
            L("How does a wombat use its bottom to stay safe?", "Its tough bottom blocks the tunnel of its burrow like a hard door so the predator can’t get past.", ""),
            B("What shape is wombat poo?", "cube (square)"),
            M("Which fact would <b>surprise</b> most people, according to the last paragraph?", ["Wombats eat roots.", "Wombats can run faster than most people.", "Wombats have small eyes.", "Wombats live in Australia."], 1)]),
    ],
    spelling=[S("There were [crums] all over the plate.", "crumbs"), S("Let’s solve the [mistery].", "mystery"),
              S("Jack was a good [detecktive].", "detective"), S("The baby wombat lives in a [powch].", "pouch"),
              S("Wombat poo is [sqare].", "square"), S("Wombats are good at [diging].", "digging")],
    grammar=[
        M("Which word is a <b>noun</b>? &nbsp;<i>The hungry dog quickly ate the sandwich.</i>", ["hungry", "quickly", "ate", "sandwich"], 3),
        M("Which word correctly completes the sentence? &nbsp;<i>There ____ crumbs all over the table.</i>", ["was", "is", "were", "be"], 2),
        B("Write the correct form of <b>eat</b>. &nbsp;<i>Rocket</i> {box} <i>Lily’s sandwich.</i>", "ate"),
        M("Which sentence is written in the <b>future</b>?", ["I ate my lunch.", "I am eating my lunch.", "I will eat my lunch later.", "I eat lunch every day."], 2),
        B("One sandwich, two {box}", "sandwiches"),
        M("Which word means the <b>same</b> as <b>grumpy</b>?", ["cheerful", "cranky", "sleepy", "funny"], 1),
        M("Which word fits? &nbsp;<i>The wombat dug ____ burrow under a log.</i>", ["it’s", "its", "its’", "it is"], 1, "its = belongs to it; it’s = it is"),
        M("Which joining word fits best? &nbsp;<i>Wombats come out ____ it gets dark.</i>", ["when", "but", "or", "so"], 0)],
    challenge=[
        B("<b>kangaroo</b> is to <b>joey</b> as <b>cow</b> is to {box}", "calf", "baby animals"),
        B("Which is the <b>odd one out</b>? &nbsp;wombat &nbsp; koala &nbsp; kangaroo &nbsp; rabbit {box}", "rabbit", "the others are Australian marsupials with pouches"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___burger &nbsp;&nbsp; ___cake &nbsp;&nbsp; ___board &nbsp;&nbsp; {box}</div>", "cheese", "cheeseburger, cheesecake, cheeseboard"),
        B("Change <b>one letter</b> in <b>DIG</b> to make an animal that barks. {box}", "DOG"),
        M("“Caught red-handed” means", ["caught with paint on your hands.", "caught while doing something wrong.", "caught a ball.", "having a sunburn."], 1),
        L("Write one more line for the play, for <b>Lily</b>. Set it out like the play, with brackets telling her what to do.", "e.g. LILY: (patting Rocket) Next time, ask first!", "1 mark: name, words to say, and an action in brackets")],
)

# ---------------------------------------------------------------- paper 17
PAPERS[17] = dict(
    passages=[
        ("The Biggest Sandcastle", [
            "Zara and her big brother Kai had one goal for the beach holiday: to build the biggest sandcastle anyone had ever seen.",
            "They started straight after breakfast. Kai carried bucket after bucket of wet sand while Zara patted the walls smooth with her spade. By lunchtime the castle had four towers, a bridge made from a piece of driftwood and a flag made from a seagull feather.",
            "People walking past stopped to take photos. A little boy asked if a real king lived inside.",
            "Then Zara noticed something. The waves were creeping closer. Each one reached a little further up the sand than the one before.",
            "“The tide’s coming in!” she cried.",
            "They dug a deep moat around the castle and built a thick wall of sand in front of it. For a while, the wall held back the water. Then a big wave crashed over the top, and the moat filled up. Slowly, the towers began to lean.",
            "Zara expected to feel upset. Instead, she started to laugh, and so did Kai. They took one last photo before the sea swallowed their castle.",
            "“Tomorrow,” said Kai, “we build it further up the beach.”"], [
            M("What was Zara and Kai’s goal?", ["to catch a fish", "to build the biggest sandcastle", "to find a real king", "to swim to a rock"], 1),
            B("What did they use to make the flag?", "a seagull feather", "", True),
            M("“The waves were creeping closer” means the waves were", ["coming further up the beach a little at a time.", "very loud.", "moving away.", "freezing cold."], 0),
            M("Why did they dig a moat and build a wall?", ["to make the castle look nicer", "to try to protect the castle from the water", "to find shells", "so the boy could swim"], 1),
            M("How did Zara feel when the castle was washed away?", ["She was very angry.", "She cried.", "She laughed about it.", "She blamed Kai."], 2),
            L("What did Kai and Zara learn? Use Kai’s words at the end to help you.", "To build further up the beach, where the tide won’t reach it.", "1 mark: build higher / away from the water")]),
        ("Getting Ready for Winter", [
            "Winter can be a hard time for animals. The days are short, the weather is cold and food is hard to find. Animals have different ways of surviving.",
            "<b>Moving away</b><br>Some animals travel to a warmer place for the winter. This is called <b>migration</b>. Every year, birds called short-tailed shearwaters fly all the way from southern Australia to the cold seas near Alaska and back again — a trip of many thousands of kilometres.",
            "<b>Sleeping it off</b><br>Other animals hibernate. This means they go into a very deep sleep. Their heartbeat and breathing slow down, so they use very little energy. The tiny mountain pygmy possum hibernates under the snow in the Australian Alps for up to seven months.",
            "<b>Saving food</b><br>In countries with snowy winters, squirrels spend autumn collecting nuts and burying them in lots of hiding places. When food is scarce, they dig them up again — although they forget where some of them are! The forgotten nuts may grow into new trees.",
            "<b>A change of clothes</b><br>The Arctic fox has a brown coat in summer. In winter, it grows a thick white coat. This keeps it warm and helps it hide in the snow while it hunts."], [
            M("What is this text mainly about?", ["how to keep warm in winter", "different ways animals survive winter", "why squirrels forget things", "the snow in the Alps"], 1),
            M("What does <b>migration</b> mean?", ["going into a deep sleep", "travelling to another place for part of the year", "growing a new coat", "burying food"], 1),
            M("Which animal in the text <b>hibernates</b>?", ["the short-tailed shearwater", "the squirrel", "the mountain pygmy possum", "the Arctic fox"], 2),
            L("Why does the Arctic fox’s coat turn white in winter? Give <b>two</b> reasons.", "It keeps it warm, and it helps it hide in the snow while it hunts.", "both reasons needed"),
            M("The headings in this text help the reader to", ["know who wrote it.", "find information quickly.", "learn new spellings.", "count the animals."], 1),
            M("The word <b>scarce</b> in the squirrel section means", ["hard to find.", "frightening.", "frozen.", "easy to find."], 0)]),
    ],
    spelling=[S("We built a huge [sandcassle].", "sandcastle"), S("The waves came [closser].", "closer"),
              S("A big wave [crashd] over the wall.", "crashed"), S("Some birds fly a long [distence].", "distance"),
              S("The possum sleeps through the [wintur].", "winter"), S("Squirrels hide nuts in [autum].", "autumn")],
    grammar=[
        M("Which word is a <b>verb</b>? &nbsp;<i>The squirrel buried its nuts under a tree.</i>", ["squirrel", "buried", "nuts", "tree"], 1),
        M("Which word correctly completes the sentence? &nbsp;<i>Zara and Kai ____ building a sandcastle.</i>", ["was", "is", "were", "has"], 2),
        B("Write the correct form of <b>swim</b>. &nbsp;<i>Yesterday the children</i> {box} <i>at the beach.</i>", "swam"),
        M("Which sentence is punctuated correctly?", ["“The tide’s coming in!” she cried.", "The tide’s coming in! she cried.", "“The tide’s coming in!” She cried.", "“The tides coming in” she cried!"], 0),
        B("One fox, two {box}", "foxes"),
        M("Which word means the <b>opposite</b> of <b>thick</b>?", ["wide", "heavy", "thin", "strong"], 2),
        M("Which word has a <b>suffix</b> that means <b>without</b>?", ["careful", "careless", "caring", "cared"], 1, "-less means without"),
        M("Which word is a <b>synonym</b> for <b>tiny</b>?", ["huge", "little", "tall", "wide"], 1)],
    challenge=[
        B("<b>squirrel</b> is to <b>nuts</b> as <b>koala</b> is to {box}", "gum leaves (eucalyptus leaves)", "what each animal eats; accept leaves"),
        B("Which is the <b>odd one out</b>? &nbsp;spade &nbsp; bucket &nbsp; towel &nbsp; snowman {box}", "snowman", "the others are things you take to the beach"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___shell &nbsp;&nbsp; ___gull &nbsp;&nbsp; ___side &nbsp;&nbsp; {box}</div>", "sea", "seashell, seagull, seaside"),
        B("Swap the letters of <b>SNAP</b> around to make things you cook in. {box}", "PANS"),
        M("“Time flies when you’re having fun” means", ["clocks can fly.", "time seems to go quickly when you enjoy yourself.", "you should not have fun.", "birds know the time."], 1),
        L("Join the two sentences using <b>because</b>.<div class=\"jumble\">The castle fell down. The tide came in.</div>", "The castle fell down because the tide came in.", "needs capital letter and full stop")],
)

# ---------------------------------------------------------------- paper 18
PAPERS[18] = dict(
    passages=[
        ("Ben’s Holiday Diary", [
            "<b>Monday</b><br>We arrived at Aunty Kate’s farm after a five-hour drive. My cousin Mia showed me the chickens, the sheep and the old red tractor. The farm smells like hay and mud. I think I am going to like it here.",
            "<b>Tuesday</b><br>I got up at 6 o’clock to help feed the calves. They suck milk from a bucket with a rubber teat, and one of them nearly pulled me over! Mia laughed so hard she had to sit down.",
            "<b>Wednesday</b><br>It poured with rain all day, so we stayed inside and played board games. Mia beat me at checkers three times in a row. Next time I will win.",
            "<b>Thursday</b><br>Best day ever! We heard a strange crying noise near the creek. It was a lamb stuck in some blackberry bushes. Aunty Kate cut it free and we carried it back to its mother. Aunty Kate said that if we hadn’t heard it, it might not have survived the night. She let me choose its name. I called it Lucky.",
            "<b>Friday</b><br>Today we have to go home. I said goodbye to the calves, the chickens and Lucky. Mia gave me a feather from her favourite hen. I wish the holidays were twice as long."], [
            M("What kind of text is this?", ["a play", "a diary", "a set of instructions", "a poem"], 1),
            B("On which day did it rain?", "Wednesday"),
            M("How many times did Mia beat Ben at checkers?", ["once", "twice", "three times", "four times"], 2),
            M("Why did Ben call the lamb <b>Lucky</b>?", ["It was born on his birthday.", "It was lucky they heard and rescued it.", "It found a four-leaf clover.", "Mia chose the name."], 1),
            M("How does Ben feel on Friday?", ["glad to be going home", "sad to leave the farm", "angry with Mia", "scared of the calves"], 1),
            L("Find <b>one</b> clue in Monday’s entry that shows Ben thought he would enjoy the farm.", "“I think I am going to like it here.”", "accept the quote or a close paraphrase")]),
        ("Seeds on the Move", [
            "Plants cannot walk, but their seeds still need to travel. If every seed fell right next to its parent plant, the young plants would have to fight for light, water and space. So plants have clever ways of sending their seeds away.",
            "<b>Blowing in the wind.</b> Dandelion seeds have tiny fluffy parachutes. A breath of wind can carry them a long way. Maple seeds have wings that make them spin like helicopters as they fall.",
            "<b>Hitching a ride.</b> Some seeds are covered in tiny hooks called burrs. They catch on the fur of passing animals, or on your socks, and drop off somewhere new. About 80 years ago, an engineer looked closely at burrs stuck to his dog and got the idea for Velcro!",
            "<b>Eaten and dropped.</b> Birds and other animals eat juicy berries and fruit. The seeds pass through their bodies and come out in their droppings — often far away from the parent plant.",
            "<b>Floating away.</b> Coconuts are seeds that float. They can drift across the ocean for weeks and grow on a new beach.",
            "<b>Pop!</b> Some seed pods dry out in the sun and suddenly burst open, flinging their seeds into the air."], [
            M("Why do seeds need to travel away from the parent plant?", ["so they can find water to swim in", "so the young plants don’t have to fight for light, water and space", "because the parent plant doesn’t want them", "so animals can eat them"], 1),
            M("Which seed travels by <b>water</b>?", ["the dandelion", "the maple", "the coconut", "the burr"], 2),
            M("How do burrs travel?", ["They float.", "They hook onto animals’ fur.", "They fly on parachutes.", "They explode."], 1),
            B("What did an engineer invent after looking at burrs?", "Velcro"),
            M("The writer says maple seeds spin “like helicopters”. This is", ["a fact about helicopters.", "a comparison to help you picture them.", "an instruction.", "an opinion about maple trees."], 1),
            L("Explain how a bird can help a seed travel.", "The bird eats the berry/fruit and the seed comes out in its droppings somewhere far away.", "")]),
    ],
    spelling=[S("We stayed at Aunty Kate’s [farme].", "farm"), S("I fed the [carves] some milk.", "calves"),
              S("The lamb was [stuk] in a bush.", "stuck"), S("We played board [gaims] inside.", "games"),
              S("Seeds can [travle] a long way.", "travel"), S("The pod [sudenly] burst open.", "suddenly")],
    grammar=[
        M("Which word is an <b>adjective</b>? &nbsp;<i>Ben heard a strange noise.</i>", ["Ben", "heard", "strange", "noise"], 2),
        M("A diary is usually written in the past tense. Which sentence is in the <b>past tense</b>?", ["I feed the calves.", "I will feed the calves.", "I fed the calves.", "I am feeding the calves."], 2),
        B("Write the correct form of <b>catch</b>. &nbsp;<i>The burr</i> {box} <i>on my sock.</i>", "caught"),
        M("Which sentence uses commas correctly?", ["I saw chickens, sheep, and, calves.", "I saw chickens sheep, and calves.", "I saw chickens, sheep and calves.", "I saw, chickens sheep and calves."], 2),
        B("One sheep, two {box}", "sheep", "the plural is the same"),
        M("Which word means the <b>same</b> as <b>drift</b>?", ["float slowly", "sink fast", "fly high", "jump up"], 0),
        M("Which word correctly completes the sentence? &nbsp;<i>Mia is ____ than Ben at checkers.</i>", ["good", "better", "best", "more good"], 1),
        M("Which pair of words are <b>homophones</b> (sound the same, different meaning)?", ["hay / hey", "farm / form", "calf / half", "lamb / lamp"], 0)],
    challenge=[
        B("<b>calf</b> is to <b>cow</b> as <b>lamb</b> is to {box}", "sheep", "baby → adult"),
        B("Which is the <b>odd one out</b>? &nbsp;tractor &nbsp; plough &nbsp; harvester &nbsp; aeroplane {box}", "aeroplane", "the others are farm machines"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___yard &nbsp;&nbsp; ___land &nbsp;&nbsp; ___house &nbsp;&nbsp; {box}</div>", "farm", "farmyard, farmland, farmhouse"),
        B("Change <b>one letter</b> in <b>SEED</b> to make a word that means <b>to give food to</b>. {box}", "FEED"),
        M("“Don’t count your chickens before they hatch” means", ["chickens are hard to count.", "don’t be sure something good will happen until it really does.", "eggs take a long time to hatch.", "always count your animals."], 1),
        L("Write a diary entry sentence about something you did yesterday. Use the past tense.", "e.g. Yesterday I rode my bike to the park.", "1 mark: past-tense verb, capital letter and full stop")],
)

# ---------------------------------------------------------------- paper 19
PAPERS[19] = dict(
    passages=[
        ("The Lemonade Stall", [
            "Isla and Omar wanted to raise money for the animal shelter down the road. They had seen a sign saying the shelter needed blankets and food for twelve new puppies.",
            "“Let’s sell lemonade,” said Isla. Omar’s mum helped them squeeze a whole bag of lemons and mix in water and sugar. They set up a table at the end of the driveway with a sign: <i>Lemonade 50c</i>.",
            "For the first hour, nobody stopped. Cars zoomed past. A man jogged by without even looking. Omar slumped in his chair. “This is hopeless,” he groaned.",
            "Isla thought for a moment. Then she grabbed a marker and added three words to the sign: <i>Help the puppies!</i>",
            "After that, people stopped all afternoon. A lady bought three cups. A bus driver bought one and told them to keep the change from his two-dollar coin. By five o’clock, they had sold 36 cups.",
            "On Monday, they took the money to the shelter. The manager was so pleased that she let them choose a name for the smallest puppy. Omar named him Lemon."], [
            M("Why did Isla and Omar sell lemonade?", ["to buy a puppy", "to raise money for the animal shelter", "to buy new blankets for themselves", "because it was hot"], 1),
            M("Why did Omar say “This is hopeless”?", ["The lemonade tasted bad.", "Nobody stopped to buy lemonade.", "It started to rain.", "Isla took the money."], 1),
            L("What did Isla add to the sign, and why do you think it worked?", "“Help the puppies!” — people wanted to help the puppies, so they knew the money was for a good cause.", "1 mark: the words + a sensible reason"),
            B("They sold 36 cups at 50c each. How much money is that (not counting any extra)?", "$18", "36 × 50c = 1800c = $18"),
            M("The word <b>slumped</b> shows that Omar was", ["excited.", "fed up and disappointed.", "very busy.", "running."], 1),
            M("Why did Omar name the puppy Lemon?", ["It was yellow.", "It liked lemons.", "The lemonade stall raised money for the puppies.", "The manager told him to."], 2)]),
        ("Should Kids Have Homework?", [
            "Many schools give students homework, but not everyone agrees that this is a good idea. Here are some arguments on both sides.",
            "<b>For homework</b><br>Some people say that homework helps children practise what they learn at school, such as spelling and times tables. Practising a little every day can make skills stronger. Homework can also show parents what their children are learning, and it teaches students to plan their time.",
            "<b>Against homework</b><br>Other people say that after a long day at school, children need time to play, rest and be with their families. Sport, music and playing outside are important too. Some children also find homework stressful, especially if there is nobody at home who can help them.",
            "<b>What do I think?</b><br>I think a <i>small</i> amount of homework is a good balance. Ten or fifteen minutes of reading or maths each night can help, while still leaving plenty of time to play. What do you think?"], [
            M("What kind of text is this?", ["a story", "a discussion that gives both sides", "a set of instructions", "a poem"], 1),
            M("Which is a reason <b>for</b> homework?", ["Children need time to play.", "It helps children practise skills like times tables.", "Some children find it stressful.", "Sport is important too."], 1),
            L("Write <b>one</b> reason <b>against</b> homework from the text.", "e.g. Children need time to play, rest and be with family / it can be stressful.", "any one reason from the Against section"),
            M("What does the writer think in the end?", ["There should be no homework.", "There should be lots of homework.", "A small amount of homework is a good balance.", "Only parents should do homework."], 2),
            M("Why does the writer end with a question?", ["They forgot the answer.", "To make the reader think about their own opinion.", "It is a riddle.", "To give an instruction."], 1),
            M("In this text, <b>balance</b> means", ["standing on one foot.", "a fair mix of two things.", "a set of scales.", "money in the bank."], 1)]),
    ],
    spelling=[S("We sold [lemmonade] at our stall.", "lemonade"), S("We wanted to raise [munny] for the shelter.", "money"),
              S("The puppies needed warm [blankits].", "blankets"), S("Nobody stopped for an [owr].", "hour"),
              S("I do my [homwork] after dinner.", "homework"), S("It can make skills [stronga].", "stronger")],
    grammar=[
        M("Which word is a <b>verb</b>? &nbsp;<i>Omar squeezed the juicy lemons.</i>", ["Omar", "squeezed", "juicy", "lemons"], 1),
        M("Which word correctly completes the sentence? &nbsp;<i>Neither Isla nor Omar ____ tired.</i>", ["were", "was", "are", "be"], 1, "neither … nor with two single people takes “was”"),
        B("Write the correct form of <b>sell</b>. &nbsp;<i>They</i> {box} <i>36 cups of lemonade.</i>", "sold"),
        M("Which sentence is a <b>question</b>?", ["Homework is fun.", "Do your homework.", "Do you like homework?", "What a lot of homework!"], 2),
        B("One puppy, two {box}", "puppies"),
        M("Which word means the <b>opposite</b> of <b>hopeless</b>?", ["hopeful", "helpless", "sad", "useless"], 0),
        M("Which word fits? &nbsp;<i>The children took ____ money to the shelter.</i>", ["there", "their", "they’re", "theyre"], 1),
        M("Which sentence is an <b>opinion</b>?", ["They sold 36 cups.", "The shelter has twelve puppies.", "Lemonade is the best drink in the world.", "The stall was at the end of the driveway."], 2)],
    challenge=[
        B("<b>lemon</b> is to <b>sour</b> as <b>sugar</b> is to {box}", "sweet", "how each one tastes"),
        B("Which is the <b>odd one out</b>? &nbsp;cent &nbsp; dollar &nbsp; coin &nbsp; kilogram {box}", "kilogram", "the others are about money"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___work &nbsp;&nbsp; ___made &nbsp;&nbsp; ___sick &nbsp;&nbsp; {box}</div>", "home", "homework, homemade, homesick"),
        B("Swap the letters of <b>MELON</b> around to make a word for a fruit used in lemonade. <small>(Hint: it starts with L.)</small> {box}", "LEMON"),
        M("“Every cloud has a silver lining” means", ["clouds are made of silver.", "something good can come from a bad situation.", "it will rain soon.", "silver is valuable."], 1),
        L("Write <b>one</b> sentence giving your own opinion about homework, with a reason.", "e.g. I think homework is good because it helps me practise my times tables.", "1 mark: clear opinion + reason (because…)")],
)

# ---------------------------------------------------------------- paper 20
PAPERS[20] = dict(
    passages=[
        ("My Dog Biscuit <small style=\"font-weight:400\">(a poem)</small>", [
            "<div class=\"poem\">My dog is called Biscuit, he’s golden and round,<br>He snuffles and snorts with his nose on the ground.<br>He chases the postman, he barks at the cat,<br>He once ate a sock and my dad’s favourite hat.</div>",
            "<div class=\"poem\">He waits by the gate when I’m walking from school,<br>He leaps in the bath, though it isn’t a pool.<br>He rolls in the mud and he digs up the beans,<br>He’s the naughtiest dog that the street’s ever seen.</div>",
            "<div class=\"poem\">But when I am sad and I curl up in bed,<br>He climbs up beside me and rests his warm head.<br>He licks at my fingers, he snuggles in tight —<br>And suddenly everything feels all right.</div>"], [
            M("What colour is Biscuit?", ["black", "white", "golden", "brown and white"], 2),
            M("Which two words from the poem <b>rhyme</b>?", ["round / ground", "cat / sock", "school / bath", "head / warm"], 0),
            B("Write <b>two</b> naughty things Biscuit has done.", "any two: chases the postman, barks at the cat, ate a sock / Dad’s hat, leaps in the bath, rolls in mud, digs up the beans", "both needed", True),
            M("How is the <b>last verse</b> different from the first two?", ["It is about a different dog.", "It shows Biscuit being kind and comforting.", "It is funnier.", "It doesn’t rhyme."], 1),
            M("The word <b>snuffles</b> describes", ["a sound Biscuit makes while sniffing.", "the way Biscuit runs.", "Biscuit’s fur.", "a type of food."], 0),
            L("How does the poet feel about Biscuit? Use the poem to explain.", "They love him even though he is naughty — he makes them feel better when they are sad.", "1 mark: love/fond + evidence from verse 3")]),
        ("The Water Cycle", [
            "The water on Earth is always moving. It travels from the ground to the sky and back again in a never-ending journey called the water cycle.",
            "<b>1. Evaporation.</b> The sun heats water in oceans, lakes and rivers. Some of the water turns into an invisible gas called water vapour, which rises into the air.",
            "<b>2. Condensation.</b> High in the sky, the air is cold. The water vapour cools down and turns back into tiny drops of water. Millions of these drops together make a cloud.",
            "<b>3. Precipitation.</b> The tiny drops bump into each other and join to make bigger, heavier drops. When they are too heavy to float, they fall to the ground as rain. If it is very cold, they may fall as snow or hail.",
            "<b>4. Collection.</b> The water runs into creeks, rivers, lakes and oceans, or soaks into the ground. Then the sun heats it again, and the cycle starts over.",
            "Because water is always being recycled, the water you drink today is very old. Some of it might even have been drunk by a dinosaur!"], [
            M("What is the water cycle?", ["a bike for riding in water", "the journey water takes from the ground to the sky and back", "a type of cloud", "a way of cleaning water"], 1),
            M("What happens during <b>evaporation</b>?", ["Water falls as rain.", "Water vapour turns into clouds.", "The sun heats water and it turns into a gas.", "Water soaks into the ground."], 2),
            B("What is a cloud made of?", "millions of tiny drops of water", "", True),
            M("Why do drops fall as rain?", ["They become too heavy to float.", "The wind pushes them down.", "The sun melts them.", "The clouds get cold."], 0),
            M("Which step comes <b>straight after</b> condensation?", ["evaporation", "precipitation", "collection", "the sun heating the ocean"], 1),
            L("Why does the writer say the water you drink might have been drunk by a dinosaur?", "Water is recycled again and again, so the same water has been on Earth for millions of years.", "")]),
    ],
    spelling=[S("My dog [chasis] the postman.", "chases"), S("He is the [norties] dog in the street.", "naughtiest"),
              S("He climbs up [besied] me.", "beside"), S("Clouds are made of tiny [dropps] of water.", "drops"),
              S("Water vapour is [invisable].", "invisible"), S("Some [warter] soaks into the ground.", "water")],
    grammar=[
        M("Which word is an <b>adverb</b>? &nbsp;<i>The rain fell heavily on the roof.</i>", ["rain", "fell", "heavily", "roof"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>The clouds ____ getting darker.</i>", ["is", "are", "was", "be"], 1),
        B("Write the correct form of <b>fall</b>. &nbsp;<i>Last night snow</i> {box} <i>on the mountain.</i>", "fell"),
        M("Which sentence uses an apostrophe to show <b>belonging</b>?", ["It’s raining.", "Dad’s hat was eaten.", "We’re going home.", "I can’t find it."], 1),
        B("One cloud, two {box}; &nbsp; one dish, two {box}", "clouds; dishes", "both needed"),
        M("Which word means the <b>same</b> as <b>invisible</b>?", ["shiny", "cannot be seen", "very cold", "very small"], 1),
        M("Which is the correct order? &nbsp;<i>(1) the cloud gets heavy (2) rain falls (3) water vapour rises</i>", ["1, 2, 3", "3, 1, 2", "2, 3, 1", "3, 2, 1"], 1),
        M("Which word has the prefix that means <b>again</b>?", ["rain", "recycle", "ready", "river"], 1, "re- + cycle")],
    challenge=[
        B("<b>heat</b> is to <b>melt</b> as <b>cold</b> is to {box}", "freeze", "what happens to ice/water"),
        B("Which is the <b>odd one out</b>? &nbsp;rain &nbsp; snow &nbsp; hail &nbsp; sunshine {box}", "sunshine", "the others are kinds of precipitation"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___fall &nbsp;&nbsp; ___melon &nbsp;&nbsp; ___proof &nbsp;&nbsp; {box}</div>", "water", "waterfall, watermelon, waterproof"),
        B("Swap the letters of <b>WAS</b> around to make a tool for cutting wood. {box}", "SAW"),
        M("“Raining cats and dogs” and “a dog’s breakfast” are both <b>idioms</b>. An idiom is", ["a word that sounds like its noise.", "a saying that doesn’t mean exactly what the words say.", "a word that rhymes.", "a type of poem."], 1),
        L("Write two lines of your own about a pet. Make the last words <b>rhyme</b>.", "e.g. My cat likes to sleep on the mat, / She’s fluffy and cuddly and terribly fat.", "1 mark: two lines with rhyming end words")],
)
