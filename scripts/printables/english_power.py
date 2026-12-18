"""Part 2 of every English paper: Word power & editing (10 questions, about 15 minutes).

A little harder than the main paper: richer vocabulary, fixing wrong words, grammar,
and neat rewriting with correct punctuation. Paper n (1-20) uses item n-1 of the
single lists and items 2(n-1), 2(n-1)+1 of the double lists, so nothing repeats.
In multiple choice the correct option is listed first (the renderer balances positions).
"""
from english_q import B, M

# (word, meaning, wrong meanings)
SYNONYM = [
    ("delighted", "very happy", ["very sad", "very tired", "very cross"]), ("exhausted", "very tired", ["very excited", "very hungry", "very cold"]),
    ("gigantic", "huge", ["tiny", "shiny", "quiet"]), ("timid", "shy", ["brave", "loud", "rude"]),
    ("vanish", "disappear", ["appear", "shout", "grow"]), ("glance", "a quick look", ["a long stare", "a loud shout", "a slow walk"]),
    ("fragile", "easily broken", ["very strong", "very heavy", "very old"]), ("cautious", "careful", ["careless", "cheerful", "clumsy"]),
    ("swift", "fast", ["slow", "late", "weak"]), ("immense", "very large", ["very small", "very fast", "very old"]),
    ("gleaming", "shining", ["dull", "broken", "dirty"]), ("peculiar", "strange", ["normal", "pretty", "boring"]),
    ("weary", "tired", ["awake", "cheerful", "busy"]), ("murmur", "speak softly", ["shout loudly", "sing high", "laugh hard"]),
    ("courageous", "brave", ["cowardly", "cruel", "careless"]), ("tremble", "shake", ["jump", "smile", "sleep"]),
    ("assist", "help", ["stop", "push", "ignore"]), ("scorching", "very hot", ["very cold", "very wet", "very windy"]),
    ("hilarious", "very funny", ["very sad", "very scary", "very boring"]), ("damp", "slightly wet", ["very dry", "very hot", "dirty"]),
]

# (sentence with <u>word</u>, meaning, wrong meanings)
CONTEXT = [
    ("The mountain path was <u>steep</u>, so we climbed slowly.", "rising sharply", ["flat and wide", "wet and muddy", "very short"]),
    ("Mia was <u>reluctant</u> to jump into the cold pool.", "not wanting to", ["very keen", "quick", "proud"]),
    ("The old bridge was <u>sturdy</u> enough to hold the truck.", "strong and solid", ["weak", "narrow", "new"]),
    ("The puppy <u>devoured</u> its dinner in seconds.", "ate very quickly and hungrily", ["left", "shared", "smelled"]),
    ("After the storm, the beach was <u>littered</u> with seaweed.", "covered in a messy way", ["cleaned", "empty of", "painted"]),
    ("Dad was <u>astonished</u> when he saw the size of the pumpkin.", "very surprised", ["bored", "angry", "sleepy"]),
    ("The lost hikers were <u>relieved</u> to see the rescue helicopter.", "glad that a worry was over", ["upset", "puzzled", "jealous"]),
    ("Please <u>examine</u> the leaf under the magnifying glass.", "look at closely", ["throw away", "eat", "colour in"]),
    ("The fox crept <u>silently</u> towards the hens.", "without making a sound", ["very loudly", "very quickly", "happily"]),
    ("Grandma keeps her <u>precious</u> rings in a velvet box.", "very valuable and special", ["cheap", "broken", "borrowed"]),
    ("The thunder made the windows <u>rattle</u>.", "shake and make a noise", ["open", "shine", "melt"]),
    ("The team was <u>determined</u> to win the final.", "really wanting to and not giving up", ["unsure", "scared", "bored"]),
    ("We <u>gazed</u> at the stars for hours.", "looked for a long time", ["shouted", "pointed", "laughed"]),
    ("The soup was <u>bland</u>, so Dad added some salt.", "without much taste", ["very spicy", "very hot", "burnt"]),
    ("Ella <u>hesitated</u> before she knocked on the door.", "paused because she was unsure", ["ran", "sang", "cried"]),
    ("The lion’s roar was <u>deafening</u>.", "extremely loud", ["very quiet", "very low", "funny"]),
    ("The <u>vast</u> desert stretched as far as we could see.", "very large", ["tiny", "crowded", "wet"]),
    ("The magician made the coin <u>reappear</u> behind my ear.", "appear again", ["disappear", "break", "spin"]),
    ("The kitten was <u>curious</u> about the box.", "wanting to find out about it", ["afraid of it", "tired of it", "angry at it"]),
    ("Sam’s room was so <u>cluttered</u> that he couldn’t find his shoes.", "full of things in a messy way", ["neat and tidy", "empty", "dark"]),
]

# (word, opposite, wrong options)
ANTONYM = [
    ("generous", "selfish", ["kind", "rich", "happy"]), ("expand", "shrink", ["grow", "stretch", "open"]),
    ("victory", "defeat", ["win", "prize", "game"]), ("shallow", "deep", ["wet", "narrow", "low"]),
    ("polite", "rude", ["kind", "quiet", "nice"]), ("temporary", "permanent", ["brief", "quick", "soon"]),
    ("accept", "refuse", ["take", "agree", "allow"]), ("bold", "timid", ["brave", "loud", "strong"]),
    ("rough", "smooth", ["bumpy", "hard", "sharp"]), ("arrive", "depart", ["come", "reach", "stay"]),
    ("frequent", "rare", ["often", "many", "common"]), ("descend", "climb up", ["go down", "fall", "slide"]),
    ("cheerful", "gloomy", ["happy", "bright", "jolly"]), ("noisy", "silent", ["loud", "busy", "crowded"]),
    ("include", "leave out", ["add", "join", "put in"]), ("tame", "wild", ["gentle", "friendly", "quiet"]),
    ("float", "sink", ["swim", "drift", "bob"]), ("sharp", "blunt", ["pointed", "thin", "shiny"]),
    ("maximum", "minimum", ["most", "biggest", "top"]), ("fresh", "stale", ["new", "clean", "cool"]),
]

# (question, best word, other words) — shades of meaning / best word choice
BEST = [
    ("Which word means the <b>most</b> hungry?", "starving", ["peckish", "hungry", "full"]),
    ("Which word means the <b>most</b> tired?", "exhausted", ["sleepy", "drowsy", "awake"]),
    ("Which word means the <b>hottest</b>?", "boiling", ["warm", "mild", "cool"]),
    ("Which word means the <b>most</b> angry?", "furious", ["cross", "annoyed", "calm"]),
    ("Which word describes the <b>loudest</b> sound?", "deafening", ["murmuring", "noisy", "quiet"]),
    ("Which word means the <b>biggest</b>?", "gigantic", ["big", "large", "small"]),
    ("Which word means the <b>most</b> frightened?", "terrified", ["nervous", "worried", "brave"]),
    ("Which word describes the <b>fastest</b> way to move?", "sprint", ["stroll", "walk", "jog"]),
    ("Which word means the <b>most</b> happy?", "overjoyed", ["pleased", "content", "glad"]),
    ("Which word means the <b>coldest</b>?", "freezing", ["cool", "chilly", "warm"]),
    ("Which word means the <b>wettest</b>?", "soaked", ["damp", "moist", "dry"]),
    ("Which word means the <b>smallest</b>?", "microscopic", ["small", "little", "medium"]),
    ("Which is the <b>quietest</b> way to speak?", "whisper", ["talk", "shout", "scream"]),
    ("Which word describes the <b>slowest</b> way to move?", "crawl", ["run", "jog", "walk"]),
    ("Which verb best shows how a tired old dog moved?", "plodded", ["raced", "bounced", "zoomed"]),
    ("Which word best shows that Mia was <b>very</b> surprised?", "astonished", ["interested", "calm", "bored"]),
    ("Which word best describes a <b>very old</b> castle?", "ancient", ["modern", "new", "shiny"]),
    ("Which word best shows that the rain was <b>very heavy</b>?", "pouring", ["drizzling", "spitting", "sprinkling"]),
    ("Which verb best shows someone eating <b>very fast</b>?", "gobbled", ["nibbled", "tasted", "sipped"]),
    ("Which word best describes a <b>very bright</b> light?", "dazzling", ["dim", "faint", "gloomy"]),
]

# (sentence, wrong word, right word) — one word in each sentence is wrong
FIX = [
    ("We was late for school this morning.", "was", "were"), ("I seen a dolphin at the beach.", "seen", "saw"),
    ("Their going to the park after lunch.", "Their", "They’re"), ("Mum brung a cake to the party.", "brung", "brought"),
    ("She runned all the way home.", "runned", "ran"), ("Can I have to apples, please?", "to", "two"),
    ("The childs played in the sandpit.", "childs", "children"), ("This is the goodest cake ever!", "goodest", "best"),
    ("Me and Sam built a cubby house.", "Me", "I (Sam and I)"), ("The book was wrote by my aunt.", "wrote", "written"),
    ("I have ate all my vegetables.", "ate", "eaten"), ("We sat on the beach and eat ice cream.", "eat", "ate"),
    ("The sheeps were eating grass.", "sheeps", "sheep"), ("Yesterday I go to the dentist.", "go", "went"),
    ("Where is you’re hat?", "you’re", "your"), ("I can’t find my shoes. Were are they?", "Were", "Where"),
    ("My sister and me went shopping.", "me", "I"), ("Him and Leo are best friends.", "Him", "He"),
    ("The bird flied over the house.", "flied", "flew"), ("We goed to the zoo on Sunday.", "goed", "went"),
    ("She don’t like spiders.", "don’t", "doesn’t"), ("Ben is the fastest of the two runners.", "fastest", "faster"),
    ("I knowed the answer straight away.", "knowed", "knew"), ("The mouses ran under the fridge.", "mouses", "mice"),
    ("The girl threw the ball to there dog.", "there", "their"), ("I am going to by a new pencil.", "by", "buy"),
    ("The wind blue the leaves away.", "blue", "blew"), ("Our team one the match!", "one", "won"),
    ("Mum read the story to my brother and I.", "I", "me"), ("He was so tired that he sleeped all afternoon.", "sleeped", "slept"),
    ("There is three eggs in the nest.", "is", "are"), ("The leafs fell from the trees.", "leafs", "leaves"),
    ("I want to here the end of the story.", "here", "hear"), ("Tom catched the ball with one hand.", "catched", "caught"),
    ("The sun shined all day.", "shined", "shone"), ("They was singing in the choir.", "was", "were"),
    ("She has drawed a picture of her cat.", "drawed", "drawn"), ("This is the worstest day!", "worstest", "worst"),
    ("We walked quick to the bus stop.", "quick", "quickly"), ("Please take you’re shoes off at the door.", "you’re", "your"),
]

GRAMMAR = [
    M("Which sentence is in the <b>past tense</b> and makes sense?", ["Yesterday we played chess.", "Yesterday we play chess.", "Yesterday we will play chess.", "Yesterday we are playing chess."], 0),
    M("Who is doing the action in this sentence? &nbsp;<i>The tired farmer milked the cows.</i>", ["the farmer", "the cows", "milked", "tired"], 0),
    M("Which group of words is a <b>complete sentence</b>?", ["The puppy chased its tail.", "Chasing its tail.", "The puppy with the red collar.", "Because the puppy was bored."], 0),
    M("Which word could replace the underlined words? &nbsp;<i><u>Ella and Max</u> went to the beach.</i>", ["They", "Them", "Us", "Their"], 0),
    M("Which word fits? &nbsp;<i>This is the ____ movie I have ever seen.</i>", ["worst", "worse", "baddest", "more bad"], 0),
    M("Which word is a <b>conjunction</b>? &nbsp;<i>We can go outside when the rain stops.</i>", ["when", "outside", "rain", "stops"], 0),
    M("Which sentence shows bags that belong to <b>more than one</b> girl?", ["The girls’ bags were wet.", "The girl’s bags were wet.", "The girls bag’s were wet.", "The girls bags’ were wet."], 0),
    M("Which word is an <b>adverb</b>? &nbsp;<i>The children waited patiently for the bus.</i>", ["patiently", "children", "waited", "bus"], 0),
    M("Which is the best way to join these sentences? &nbsp;<i>It was raining. We played inside.</i>", ["It was raining, so we played inside.", "It was raining but we played inside.", "It was raining or we played inside.", "It was raining because we played inside."], 0),
    M("Which word fits? &nbsp;<i>Neither of the boys ____ ready.</i>", ["was", "were", "are", "be"], 0, "neither = not one, so “was”"),
    M("Which word fits? &nbsp;<i>The flock of birds ____ south every winter.</i>", ["flies", "fly", "flying", "flown"], 0, "one flock"),
    M("Which noun group gives the <b>most</b> detail?", ["a huge, hairy spider", "a spider", "the spider", "some spiders"], 0),
    M("Which word is a <b>preposition</b> (tells where)? &nbsp;<i>The ball rolled under the car.</i>", ["under", "ball", "rolled", "car"], 0),
    M("Which of these needs a <b>question mark</b>?", ["Did you see my kite", "I wonder if you saw my kite", "Tell me if you saw my kite", "I saw your kite"], 0),
    M("Which word fits? &nbsp;<i>I have ____ my homework.</i>", ["done", "did", "do", "doing"], 0),
    M("Which word is a <b>pronoun</b>? &nbsp;<i>The teacher gave us a sticker.</i>", ["us", "teacher", "gave", "sticker"], 0),
    M("Which sentence uses <b>their</b> correctly?", ["The twins rode their bikes.", "Their is a dog outside.", "Their going home now.", "Put it over their."], 0),
    M("Which word is the <b>verb</b>? &nbsp;<i>The tiny ant carried a crumb across the table.</i>", ["carried", "tiny", "crumb", "across"], 0),
    M("Which word fits? &nbsp;<i>Sam can run ____ than me.</i>", ["faster", "fastest", "more fast", "fast"], 0),
    M("Which sentence is in the <b>future tense</b>?", ["We will visit Grandma on Sunday.", "We visited Grandma on Sunday.", "We visit Grandma every Sunday.", "We were visiting Grandma."], 0),
    M("Which word fits best? &nbsp;<i>I’ll come to the party ____ it is cancelled.</i>", ["unless", "because", "so", "and"], 0),
    M("Which word is an <b>adjective</b>? &nbsp;<i>The cheeky monkey stole a banana.</i>", ["cheeky", "monkey", "stole", "banana"], 0),
    M("Which sentence is correct?", ["Max and I are going to the shop.", "Max and me are going to the shop.", "Me and Max is going to the shop.", "I and Max are going to the shop."], 0),
    M("Which word could replace <b>said</b> to show Ruby was angry? &nbsp;<i>“Give it back!” said Ruby.</i>", ["snapped", "whispered", "giggled", "sighed"], 0),
    M("Which is the correct order of describing words?", ["a big red ball", "a red big ball", "a ball big red", "red a big ball"], 0),
    M("Which word fits? &nbsp;<i>There ____ a lot of noise outside.</i>", ["was", "were", "are", "have"], 0),
    M("Which sentence uses a comma correctly?", ["Before dinner, we fed the dog.", "Before, dinner we fed the dog.", "Before dinner we, fed the dog.", "Before dinner we fed, the dog."], 0),
    M("Which word means <i>belonging to it</i>?", ["its", "it’s", "its’", "it is"], 0),
    M("What is the <b>base word</b> of <i>unhelpful</i>?", ["help", "un", "ful", "unhelp"], 0),
    M("Which ending turns <b>quick</b> into a word that tells <i>how</i>?", ["-ly", "-er", "-est", "-ful"], 0),
    M("Which sentence is in the <b>present tense</b>?", ["The baby is sleeping.", "The baby slept.", "The baby will sleep.", "The baby had slept."], 0),
    M("Which word is a <b>noun</b>? &nbsp;<i>Our kindness made her smile.</i>", ["kindness", "our", "made", "smile"], 0, "kindness is a thing you can’t touch — an abstract noun"),
    M("Which sentence uses capital letters correctly?", ["We saw the Opera House in Sydney on Tuesday.", "We saw the opera house in sydney on Tuesday.", "We saw the Opera House in Sydney on tuesday.", "we saw the Opera House in Sydney on Tuesday."], 0),
    M("Which word fits? &nbsp;<i>The cake tasted ____.</i>", ["delicious", "deliciously", "deliciousness", "delicioused"], 0),
    M("Which word means the opposite of <b>appear</b>?", ["disappear", "unappear", "misappear", "reappear"], 0),
    M("Which sentence is a <b>command</b>?", ["Please wash your hands before lunch.", "You washed your hands.", "Did you wash your hands?", "Your hands are clean!"], 0),
    M("Which joining word shows a <b>choice</b>?", ["or", "and", "because", "so"], 0),
    M("Which word fits? &nbsp;<i>Each of the players ____ a medal.</i>", ["gets", "get", "getting", "are getting"], 0),
    M("Which sentence tells about something happening <b>right now</b>?", ["Lily is painting a picture.", "Lily painted a picture.", "Lily will paint a picture.", "Lily had painted a picture."], 0),
    M("Which is a <b>compound word</b> (two words joined)?", ["toothbrush", "brushing", "brushes", "brushed"], 0),
]

# (sentence with no capitals or punctuation, correct version)
PUNCT = [
    ("on monday sam went to the park", "On Monday Sam went to the park."),
    ("where are my shoes asked leo", "“Where are my shoes?” asked Leo."),
    ("i bought apples bananas grapes and pears", "I bought apples, bananas, grapes and pears."),
    ("watch out shouted mum", "“Watch out!” shouted Mum."),
    ("its jacks birthday on friday", "It’s Jack’s birthday on Friday."),
    ("we visited melbourne in april", "We visited Melbourne in April."),
    ("can we go swimming today", "Can we go swimming today?"),
    ("after school ella and i played chess", "After school, Ella and I played chess."),
    ("dont forget your hat said dad", "“Don’t forget your hat,” said Dad."),
    ("the dogs bone was buried in the garden", "The dog’s bone was buried in the garden."),
    ("what a beautiful rainbow", "What a beautiful rainbow!"),
    ("mrs chen teaches year 3 at hill park school", "Mrs Chen teaches Year 3 at Hill Park School."),
    ("i cant find my pencil case", "I can’t find my pencil case."),
    ("we need eggs flour milk and sugar for the cake", "We need eggs, flour, milk and sugar for the cake."),
    ("is it time for lunch yet asked kai", "“Is it time for lunch yet?” asked Kai."),
    ("my best friend lives in perth", "My best friend lives in Perth."),
    ("on saturday we went to bondi beach", "On Saturday we went to Bondi Beach."),
    ("help me cried the little mouse", "“Help me!” cried the little mouse."),
    ("the twins bikes were left in the rain", "The twins’ bikes were left in the rain."),
    ("were going camping in july", "We’re going camping in July."),
    ("lucas asked can i have a turn", "Lucas asked, “Can I have a turn?”"),
    ("the koala ate slept and ate again", "The koala ate, slept and ate again."),
    ("have you finished your book yet", "Have you finished your book yet?"),
    ("i live on rose street in hobart", "I live on Rose Street in Hobart."),
    ("goodnight said mum turning off the light", "“Goodnight,” said Mum, turning off the light."),
    ("theyre late for the bus", "They’re late for the bus."),
    ("how many legs does a spider have", "How many legs does a spider have?"),
    ("our cat milo is black white and grey", "Our cat Milo is black, white and grey."),
    ("christmas is in december", "Christmas is in December."),
    ("wow that was amazing yelled ruby", "“Wow, that was amazing!” yelled Ruby."),
    ("the teachers desk was very tidy", "The teacher’s desk was very tidy."),
    ("on anzac day we went to the dawn service", "On Anzac Day we went to the dawn service."),
    ("i wasnt scared said ben", "“I wasn’t scared,” said Ben."),
    ("we saw lions zebras and giraffes at the zoo", "We saw lions, zebras and giraffes at the zoo."),
    ("did you remember to feed the fish", "Did you remember to feed the fish?"),
    ("dr patel works at the hospital in darwin", "Dr Patel works at the hospital in Darwin."),
    ("stop right there said the police officer", "“Stop right there!” said the police officer."),
    ("ivy and noahs house has a red door", "Ivy and Noah’s house has a red door."),
    ("next tuesday is my sisters birthday", "Next Tuesday is my sister’s birthday."),
    ("please pass the salt said grandpa", "“Please pass the salt,” said Grandpa."),
]

for _lst, _k in ((SYNONYM, 20), (CONTEXT, 20), (ANTONYM, 20), (BEST, 20), (FIX, 40), (GRAMMAR, 40), (PUNCT, 40)):
    assert len(_lst) == _k, (_k, len(_lst))
for _s, _w, _r in FIX:
    assert _w in _s.replace("“", " ").replace("”", " "), _s


def power(n):
    """The 10 Word power & editing questions for English paper n (1-20)."""
    i = n - 1
    w, m_, wrong = SYNONYM[i]
    s, cm, cw = CONTEXT[i]
    a, opp, aw = ANTONYM[i]
    bq, bw, bo = BEST[i]
    out = [
        M(f"Which word or words mean the <b>same</b> as <b>{w}</b>?", [m_] + wrong, 0),
        M(f"Read the sentence. What does the underlined word mean?<div class=\"jumble\" style=\"font-style:normal\">{s}</div>", [cm] + cw, 0),
        M(f"Which word means the <b>opposite</b> of <b>{a}</b>?", [opp] + aw, 0),
        M(bq, [bw] + bo, 0),
    ]
    for k in (2 * i, 2 * i + 1):
        sent, wr, rt = FIX[k]
        out.append(B(f"One word in this sentence is <b>wrong</b>. Write the correct word.<div class=\"jumble\" style=\"font-style:normal\">{sent}</div>{{box}}",
                     rt, f"“{wr}” should be “{rt}”"))
    out += [GRAMMAR[2 * i], GRAMMAR[2 * i + 1]]
    for k in (2 * i, 2 * i + 1):
        raw, right = PUNCT[k]
        out.append(dict(kind="neat", text="Write this sentence out <b>neatly</b>, with the correct capital letters and punctuation.", raw=raw,
                        answer=right, note="capital letters + punctuation all needed", ext=False))
    return [dict(q) for q in out]
