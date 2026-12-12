"""Content for Year 3 English practice papers 1-10 (all passages are original).

M(text, options, correct_index)  multiple choice
B(text, answer)                   short answer box
L(text, answer)                   written answer on lines
S(sentence with [wrong], right)   spelling: one misspelt word, shown underlined
"""


def M(text, opts, ans, note=""):
    return ("mc", text, opts, ans, note)


def B(text, ans, note="", wide=False):
    return ("box", text, ans, note, wide)


def L(text, ans, note=""):
    return ("lines", text, ans, note)


def S(sentence, right):
    return ("spell", sentence, right)


PAPERS = {}

# ---------------------------------------------------------------- paper 1
PAPERS[1] = dict(
    passages=[
        ("The Kite on the Roof", [
            "Mia had been waiting all week for a windy day. On Saturday morning, the trees outside her window were bending and swaying, so she grabbed her red kite and raced to the park with her little brother, Theo.",
            "At first the kite would not fly. It flipped over and crashed into the grass three times. Theo giggled, but Mia did not give up. She checked the string, ran faster and let the wind lift the kite gently out of her hands. Up it went, higher and higher, until it was a tiny red diamond against the clouds.",
            "“It’s touching the sky!” Theo shouted.",
            "Suddenly, a strong gust tugged the string from Mia’s fingers. The kite swooped over the fence and landed on the roof of the old library.",
            "Mia’s heart sank. She stared at the roof, then at the kite’s long tail flapping in the wind. Theo slipped his hand into hers. “Maybe the librarian can help,” he whispered.",
            "Mrs Patel, the librarian, smiled when she heard what had happened. She fetched a tall ladder and a broom and, with one careful sweep, brushed the kite off the edge of the roof. It floated down straight into Mia’s arms.",
            "“Thank you!” said Mia. “Next time, I’ll hold on tighter.”",
            "“And next time,” laughed Mrs Patel, “fly it a little further from my roof!”"], [
            M("Why did Mia go to the park?", ["to visit the library", "to fly her kite", "to play with Theo’s ball", "to climb the trees"], 1),
            M("How did Mia know it was a windy day?", ["Theo told her.", "She heard it on the radio.", "The trees were bending and swaying.", "Her kite was flapping."], 2),
            B("How many times did the kite crash before it flew?", "three (3)"),
            M("“Mia’s heart sank” means Mia felt", ["excited.", "disappointed.", "angry.", "sleepy."], 1),
            B("Who got the kite down from the roof?", "Mrs Patel (the librarian)", wide=True),
            M("What does the story mostly show about Mia?", ["She gives up easily.", "She keeps trying.", "She is unkind to Theo.", "She is scared of heights."], 1, "she didn’t give up when the kite crashed")]),
        ("Amazing Octopuses", [
            "Octopuses are sea animals with eight arms and no bones. Because their bodies are soft, they can squeeze through a gap as small as a coin!",
            "An octopus has three hearts and blue blood. Two of the hearts pump blood to its gills, where it takes in oxygen from the water. The third heart pumps blood around the rest of its body.",
            "Octopuses are masters of disguise. Special cells in their skin let them change colour in less than a second. They can match the rocks, sand or coral around them, which helps them hide from sharks and other predators.",
            "If an octopus is still in danger, it can squirt a cloud of dark ink. The ink confuses the predator and gives the octopus time to jet away.",
            "Scientists think octopuses are very clever. In aquariums, some octopuses have learnt to unscrew jars to reach the food inside. Others have even escaped from their tanks!",
            "Most octopuses live for only one or two years. During their short lives they eat crabs, shellfish and small fish, which they grab with the suckers on their arms."], [
            M("How many hearts does an octopus have?", ["one", "two", "three", "eight"], 2),
            M("Why can an octopus squeeze through tiny gaps?", ["It has no bones.", "It has blue blood.", "It has eight arms.", "It can squirt ink."], 0),
            L("How does the ink help an octopus? Write your answer.", "It confuses the predator so the octopus can escape / jet away.", "accept any answer about confusing or getting away from a predator"),
            M("In the text, the word <b>predators</b> means", ["animals that hunt other animals.", "scientists who study the sea.", "people who work at aquariums.", "small fish and crabs."], 0),
            M("Which fact shows that octopuses are clever?", ["They have blue blood.", "They live for one or two years.", "They can unscrew jars to reach food.", "They eat crabs and shellfish."], 2),
            M("This text was mostly written to", ["tell a funny story.", "give facts about octopuses.", "explain how to keep a pet octopus.", "persuade you to visit the beach."], 1)]),
    ],
    spelling=[S("We went to the [beech] for a swim.", "beach"), S("My [freind] came over after school.", "friend"),
              S("I had a cheese [sandwitch] for lunch.", "sandwich"), S("We need to [bild] a new fence.", "build"),
              S("The baby was sleeping [peacefuly].", "peacefully"), S("She was very [exited] about her party.", "excited")],
    grammar=[
        M("Which word is a <b>verb</b> (doing word)? &nbsp;<i>The happy dog ran across the yard.</i>", ["happy", "dog", "ran", "yard"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>Tom and Sara ____ going to the zoo.</i>", ["is", "am", "are", "was"], 2),
        M("Which sentence is punctuated correctly?", ["where is my hat?", "Where is my hat?", "Where is my hat.", "where is my Hat?"], 1),
        B("One mouse, two {box}", "mice"),
        B("Write the correct form of <b>swim</b>. &nbsp;<i>Yesterday I</i> {box} <i>in the pool.</i>", "swam"),
        M("Which word could replace <b>big</b>? &nbsp;<i>We saw a big elephant at the zoo.</i>", ["tiny", "enormous", "quiet", "quick"], 1),
        M("Which shows a hat that <b>belongs to Ben</b>?", ["Bens hat", "Ben’s hat", "Bens’ hat", "Ben,s hat"], 1),
        M("Which joining word fits best? &nbsp;<i>I wanted to play outside ____ it was raining.</i>", ["because", "but", "so", "or"], 1)],
    challenge=[
        B("<b>hot</b> is to <b>cold</b> as <b>up</b> is to {box}", "down", "opposites"),
        B("Which word is the <b>odd one out</b>? &nbsp;apple &nbsp; carrot &nbsp; banana &nbsp; grape {box}", "carrot", "it is a vegetable; the others are fruit"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___ball &nbsp;&nbsp; ___man &nbsp;&nbsp; ___flake &nbsp;&nbsp; {box}</div>", "snow", "snowball, snowman, snowflake"),
        B("Change <b>one letter</b> at a time to turn CAT into DOG. Each step must be a real word.<div class=\"big\">CAT → COT → {box} → DOG</div>", "COG or DOT", "CAT → COT → COG → DOG, or CAT → COT → DOT → DOG"),
        M("“It’s raining cats and dogs” means", ["animals are falling from the sky.", "it is raining very heavily.", "pets are playing in the rain.", "it is only a little bit wet."], 1),
        L("Put the words in order to make a sentence. Use a capital letter and a full stop.<div class=\"jumble\">park &nbsp; to &nbsp; the &nbsp; went &nbsp; we &nbsp; Saturday &nbsp; on</div>", "We went to the park on Saturday.", "also accept “On Saturday we went to the park.” — needs the capital letter and full stop")],
)

# ---------------------------------------------------------------- paper 2
PAPERS[2] = dict(
    passages=[
        ("Grandpa’s Giant Pumpkin", [
            "Every spring, Grandpa planted one pumpkin seed in the sunniest corner of his garden. “This year,” he told Leo, “we are going to grow the biggest pumpkin in town.”",
            "Leo helped him every Saturday. They pulled out weeds, watered the soil and put straw under the pumpkin so it would not rot. By summer, the pumpkin was as big as a beach ball. By autumn, it was so big that Leo could sit on it!",
            "The town show was on the first Saturday in April. Grandpa borrowed a trolley from Mr Chen next door, and it took four people to roll the pumpkin onto it.",
            "At the show, Leo spotted a pumpkin that was even bigger than theirs. His shoulders drooped. “We won’t win,” he sighed.",
            "When the judges had finished, they pinned a blue ribbon on Grandpa’s pumpkin. It said <i>Second Prize</i>. Leo looked up at Grandpa, expecting him to be sad, but Grandpa was grinning from ear to ear.",
            "“The second biggest pumpkin in town!” he laughed. “And next year we will have two helpers — you and your little sister.”"], [
            M("Where did Grandpa plant the seed?", ["in a pot on the window sill", "in the sunniest corner of his garden", "next to Mr Chen’s fence", "at the town show"], 1),
            M("Why did they put straw under the pumpkin?", ["to keep it warm", "to stop birds eating it", "so it would not rot", "to make it grow faster"], 2),
            B("How many people did it take to roll the pumpkin onto the trolley?", "four (4)"),
            M("“His shoulders drooped” shows that Leo felt", ["proud.", "disappointed.", "excited.", "angry."], 1),
            M("What prize did the pumpkin win?", ["First Prize", "Third Prize", "Second Prize", "no prize"], 2),
            L("Why was Grandpa grinning even though the pumpkin did not win first prize?", "He was proud / happy that it was the second biggest pumpkin in town (and he was excited about next year).", "accept any answer about being proud or happy with second place")]),
        ("How Bees Make Honey", [
            "Honey bees live together in a hive. One hive can be home to more than 50 000 bees, but there is only one queen. The queen’s job is to lay eggs — sometimes up to 2000 in a single day!",
            "Most bees in the hive are worker bees. Worker bees fly from flower to flower collecting a sweet liquid called nectar. They suck up the nectar with a long, straw-like tongue and store it in a special honey stomach.",
            "Back at the hive, the workers pass the nectar to other bees, who chew it and spread it into the wax cells of the honeycomb. Then the bees fan their wings very fast. The moving air dries out the nectar until it becomes thick, sticky honey. Finally, the bees seal each cell with a cap of wax.",
            "Bees make honey so they have food to eat in winter, when there are few flowers. A strong hive makes much more honey than it needs, so beekeepers can share some of it.",
            "Bees help plants too. As they visit flowers, yellow pollen sticks to their hairy bodies and is carried to the next flower. This helps the plants make seeds and fruit."], [
            M("How many queens live in a hive?", ["one", "two", "fifty", "2000"], 0),
            M("What is nectar?", ["a type of wax", "a sweet liquid from flowers", "a bee’s tongue", "a kind of pollen"], 1),
            M("Why do the bees fan their wings over the honeycomb?", ["to keep cool", "to scare away birds", "to wake the queen", "to dry out the nectar"], 3),
            M("Which of these happens <b>last</b>?", ["Bees collect nectar.", "Bees fan their wings.", "Bees seal the cells with wax.", "Bees chew the nectar."], 2),
            L("Write one way that bees help plants.", "They carry pollen from flower to flower, which helps plants make seeds and fruit."),
            M("In paragraph 3, the word <b>seal</b> means", ["close up.", "a sea animal.", "open.", "fill with water."], 0)]),
    ],
    spelling=[S("We saw a [rainbo] after the storm.", "rainbow"), S("I [allways] brush my teeth before bed.", "always"),
              S("Our [hous] has a red door.", "house"), S("She [tryed] her best in the race.", "tried"),
              S("Please be [carefull] with the glass.", "careful"), S("Our [techer] reads us a story every day.", "teacher")],
    grammar=[
        M("Which word is an <b>adjective</b> (describing word)? &nbsp;<i>The fluffy cat slept on the mat.</i>", ["cat", "fluffy", "slept", "mat"], 1),
        M("Which word correctly completes the sentence? &nbsp;<i>I ate ____ orange for lunch.</i>", ["a", "an", "two", "these"], 1),
        B("Write the correct form of <b>run</b>. &nbsp;<i>Yesterday I</i> {box} <i>to school.</i>", "ran"),
        M("Which sentence uses capital letters correctly?", ["my dog is called max.", "My Dog is called max.", "my Dog is Called Max.", "My dog is called Max."], 3),
        B("One baby, two {box}", "babies"),
        M("Which word means the <b>same</b> as <b>enormous</b>?", ["tiny", "gigantic", "noisy", "gentle"], 1),
        M("What is the short way to write <b>do not</b>?", ["dont", "do’nt", "don’t", "doesn’t"], 2),
        M("Which word fits? &nbsp;<i>Sara lost ____ hat at the park.</i>", ["her", "she", "hers", "herself"], 0)],
    challenge=[
        B("<b>bird</b> is to <b>nest</b> as <b>bee</b> is to {box}", "hive", "where each one lives"),
        B("Which word is the <b>odd one out</b>? &nbsp;red &nbsp; blue &nbsp; happy &nbsp; green {box}", "happy", "the others are colours"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___fly &nbsp;&nbsp; ___cup &nbsp;&nbsp; ___milk &nbsp;&nbsp; {box}</div>", "butter", "butterfly, buttercup, buttermilk"),
        B("Swap the letters of <b>EAT</b> around to make a hot drink. {box}", "tea"),
        M("“It was a piece of cake” means", ["it was very easy.", "it was a tasty dessert.", "it was a small slice.", "it was a birthday party."], 0),
        L("Put the words in order to make a sentence. Use a capital letter and a full stop.<div class=\"jumble\">garden &nbsp; the &nbsp; in &nbsp; played &nbsp; children &nbsp; the</div>", "The children played in the garden.", "needs the capital letter and full stop")],
)

# ---------------------------------------------------------------- paper 3
PAPERS[3] = dict(
    passages=[
        ("The Swimming Carnival", [
            "Isla’s tummy felt full of butterflies. It was the school swimming carnival, and she was in the 50-metre freestyle race for the very first time.",
            "Last year she could only swim half a lap. All winter she had practised at the pool with her coach, Mr Ray. “Long arms, big kicks, and don’t look back,” he always said.",
            "The whistle blew. Isla dived in, and the cold water took her breath away. She swam as hard as she could. Halfway down the pool her arms began to ache, and she could see two girls ahead of her.",
            "“Long arms, big kicks,” she told herself. She did not look back.",
            "When Isla touched the wall, she pulled off her goggles and looked up at the board. She had come third! Her mum was jumping up and down in the stands, waving a towel like a flag.",
            "Isla did not win a gold ribbon that day, but she had the widest smile in the whole pool. She had swum the full race without stopping."], [
            M("“Isla’s tummy felt full of butterflies” means she felt", ["hungry.", "nervous.", "sick.", "sleepy."], 1),
            B("Who is Isla’s coach?", "Mr Ray", wide=True),
            M("How far could Isla swim last year?", ["50 metres", "a full lap", "half a lap", "two laps"], 2),
            M("Why did Isla say “Long arms, big kicks” to herself?", ["to remember the swimming rules", "to keep going when she was tired", "to make the other girls laugh", "because her mum told her to"], 1),
            B("What place did Isla come in the race?", "third"),
            L("Why was Isla smiling even though she did not win?", "She had swum the full race without stopping / she had done much better than last year.", "accept any answer about her improving or finishing the race")]),
        ("Little Penguins", [
            "Little penguins are the smallest penguins in the world. They are only about 33 centimetres tall — a little taller than a school ruler — and weigh about one kilogram. They live along the southern coasts of Australia and New Zealand.",
            "Unlike most penguins, little penguins have blue and white feathers. This is why they are sometimes called fairy penguins or blue penguins.",
            "Little penguins spend the day at sea, diving for small fish and squid. They can swim up to 50 kilometres in one day! At sunset, they come out of the water in small groups and waddle up the beach to their burrows. People call this the penguin parade.",
            "Their burrows are holes in the sand dunes or gaps under rocks. Here the penguins rest, and each pair raises one or two chicks a year.",
            "Little penguins face many dangers, such as foxes, dogs, cats and plastic rubbish in the sea. In some places, people have built fences and special nesting boxes to keep the penguins safe."], [
            M("About how tall is a little penguin?", ["3 centimetres", "1 metre", "33 centimetres", "50 centimetres"], 2),
            M("Why are they sometimes called blue penguins?", ["They live in blue water.", "They have blue and white feathers.", "They are sad.", "They eat blue fish."], 1),
            B("What do people call it when the penguins waddle up the beach at sunset?", "the penguin parade", wide=True),
            M("Where do little penguins rest?", ["in trees", "on boats", "in the water", "in burrows"], 3),
            L("Write <b>two</b> dangers that little penguins face.", "any two of: foxes, dogs, cats, plastic rubbish"),
            M("What kind of text is this?", ["a story", "an information report", "a poem", "a letter"], 1)]),
    ],
    spelling=[S("The [elefant] sprayed water with its trunk.", "elephant"), S("I [cauht] the ball with one hand.", "caught"),
              S("Our [scool] has a big oval.", "school"), S("She [whent] to the shop for milk.", "went"),
              S("The [lite] in my room is too bright.", "light"), S("We will play again [tomorow].", "tomorrow")],
    grammar=[
        M("Which word tells you <b>how</b> the turtle walked? &nbsp;<i>The turtle walked slowly to the water.</i>", ["turtle", "walked", "slowly", "water"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>Yesterday we ____ to the beach.</i>", ["go", "goes", "went", "going"], 2),
        M("Which sentence should end with a <b>question mark</b>?", ["What time is it", "I like pizza", "Close the door", "It is hot today"], 0),
        B("One leaf, two {box}", "leaves"),
        M("Which joining word fits best? &nbsp;<i>I was hungry, ____ I made a sandwich.</i>", ["because", "but", "so", "or"], 2),
        M("Which word means the <b>opposite</b> of <b>ancient</b>?", ["old", "modern", "tall", "broken"], 1),
        M("Which sentence uses speech marks correctly?", ["“Come here, said Dad.”", "“Come here,” said Dad.", "Come here, “said Dad.”", "“Come” here, said Dad."], 1),
        B("Add a beginning to <b>happy</b> to make a word that means <b>not happy</b>. {box}", "unhappy")],
    challenge=[
        B("<b>puppy</b> is to <b>dog</b> as <b>kitten</b> is to {box}", "cat", "baby animal → grown-up animal"),
        B("Which is the <b>odd one out</b>? &nbsp;triangle &nbsp; square &nbsp; circle &nbsp; cube {box}", "cube", "it is a 3D shape; the others are flat"),
        B("An animal is hidden across two words in this sentence. Find it. &nbsp;<i>I saw her at the shop.</i> {box}", "rat", "he<u>r at</u>"),
        B("Change <b>one letter</b> at a time. Each step must be a real word.<div class=\"big\">PIG → {box} → BAG</div>", "BIG", "PIG → BIG → BAG"),
        M("“To let the cat out of the bag” means", ["to tell a secret.", "to free a pet.", "to go shopping.", "to be very angry."], 0),
        M("Which word reads the <b>same forwards and backwards</b>?", ["noon", "moon", "soon", "spoon"], 0)],
)

# ---------------------------------------------------------------- paper 4
PAPERS[4] = dict(
    passages=[
        ("The Robot Who Wanted to Dance", [
            "In a busy factory lived a robot called Bolt. Every day, Bolt lifted boxes from one belt and put them on another. Lift, turn, drop. Lift, turn, drop.",
            "One afternoon, music drifted through the window from the park next door. Bolt’s light flashed yellow. His metal feet began to tap. <i>Tap, tap, clank!</i>",
            "“Stop that noise!” grumbled Dot, the oldest robot. “Robots don’t dance. Robots work.”",
            "But every lunchtime, Bolt practised. He tried spinning and fell over. He tried jumping and dented the floor. The other robots shook their heads.",
            "On the day of the factory’s birthday party, the music player broke. Everyone groaned. Then Bolt stepped forward. He tapped his feet and clapped his hands, making a beat — <i>tap, clank, tap, clank</i>. One by one the other robots joined in, until the whole factory was dancing.",
            "Even Dot was swinging her arms. “Well,” she beeped, “maybe robots can do more than work after all.”"], [
            B("What is the robot’s name?", "Bolt"),
            M("What was Bolt’s job?", ["dancing at parties", "fixing music players", "lifting boxes from one belt to another", "cleaning the floor"], 2),
            M("Where did the music come from?", ["the factory", "the park next door", "Dot’s radio", "the party"], 1),
            M("What happened when Bolt tried jumping?", ["He fell over.", "He flew.", "He broke the music player.", "He dented the floor."], 3),
            M("At the start of the story, Dot thinks Bolt’s tapping is", ["brave.", "clever.", "noisy.", "kind."], 2),
            L("How did Bolt save the birthday party?", "When the music player broke, he made a beat with his feet and hands so everyone could dance.")]),
        ("Volcanoes", [
            "A volcano is an opening in the Earth’s crust. Deep under the ground it is so hot that rock melts into a thick, glowing liquid called magma.",
            "Sometimes gas and pressure push the magma up towards the surface. When it bursts out of the volcano, this is called an eruption. Once magma reaches the surface, it is called lava.",
            "Lava can be hotter than 1000 °C. As it flows down the side of the volcano, it slowly cools and hardens into new rock. Over many years, eruptions can build a volcano into a tall mountain.",
            "Some volcanoes are <b>active</b>, which means they have erupted recently and could erupt again. Others are <b>dormant</b>, or ‘sleeping’, and have not erupted for a very long time. <b>Extinct</b> volcanoes will never erupt again.",
            "Scientists who study volcanoes are called volcanologists. They use special tools to measure the ground shaking and the gases coming out, so they can warn people if an eruption might be coming."], [
            M("What is magma?", ["melted rock under the ground", "a type of mountain", "a volcano scientist", "cold, hard rock"], 0),
            M("What is magma called once it reaches the surface?", ["gas", "crust", "lava", "ash"], 2),
            M("A <b>dormant</b> volcano is one that", ["erupts every day.", "has not erupted for a long time.", "will never erupt again.", "is under the sea."], 1),
            B("What are scientists who study volcanoes called?", "volcanologists", wide=True),
            L("Why do volcanologists measure the ground shaking and the gases?", "So they can warn people if an eruption might be coming."),
            M("Which heading would best suit paragraph 3?", ["Sleeping volcanoes", "Hot lava makes new rock", "Volcano scientists", "What is magma?"], 1)]),
    ],
    spelling=[S("We saw a [snaik] in the bush.", "snake"), S("The [nite] sky was full of stars.", "night"),
              S("My [bruther] is seven years old.", "brother"), S("Mum [bort] some bread at the bakery.", "bought"),
              S("Can you help me, [plees]?", "please"), S("We watched a funny [moovie] on Friday.", "movie")],
    grammar=[
        M("Which word is a <b>noun</b> (naming word)? &nbsp;<i>The tall girl kicked the ball.</i>", ["tall", "kicked", "ball", "the"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>She ____ playing the piano right now.</i>", ["am", "is", "are", "were"], 1),
        B("Write the correct form of <b>eat</b>. &nbsp;<i>Yesterday I</i> {box} <i>a mango.</i>", "ate"),
        M("Which sentence has the full stop in the right place?", ["We went. to the park", "We went to the park.", "We. went to the park", "We went to. the park"], 1),
        B("One child, two {box}", "children"),
        M("Which sentence uses commas correctly?", ["I packed a hat a towel, sunscreen and a drink.", "I packed a hat, a towel, sunscreen and a drink.", "I packed, a hat a towel sunscreen and a drink.", "I packed a hat, a towel sunscreen, and, a drink."], 1),
        M("Which word means the <b>opposite</b> of <b>brave</b>?", ["strong", "kind", "afraid", "happy"], 2),
        M("Which word fits? &nbsp;<i>The dogs wagged ____ tails.</i>", ["their", "there", "they’re", "them"], 0)],
    challenge=[
        B("<b>fish</b> is to <b>swim</b> as <b>bird</b> is to {box}", "fly", "how each one moves"),
        B("Which is the <b>odd one out</b>? &nbsp;January &nbsp; Monday &nbsp; March &nbsp; June {box}", "Monday", "it is a day; the others are months"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___ball &nbsp;&nbsp; ___print &nbsp;&nbsp; ___path &nbsp;&nbsp; {box}</div>", "foot", "football, footprint, footpath"),
        B("Swap the letters of <b>LISTEN</b> around to make a word that means <b>very quiet</b>. {box}", "silent"),
        M("“I am all ears” means", ["I have big ears.", "I am listening carefully.", "I can’t hear anything.", "I am very tired."], 1),
        L("Put the words in order to make a sentence. Use a capital letter and a full stop.<div class=\"jumble\">lunch &nbsp; his &nbsp; forgot &nbsp; Ben &nbsp; at &nbsp; school</div>", "Ben forgot his lunch at school.", "needs the capital letter and full stop")],
)

# ---------------------------------------------------------------- paper 5
PAPERS[5] = dict(
    passages=[
        ("Camping Under the Stars", [
            "It was Noah’s first time camping. Dad parked the car near a river, and together they put up the green tent. The poles kept falling down, and they both ended up laughing in a heap of canvas.",
            "After dinner, Dad lit a small campfire. They toasted marshmallows until they were golden on the outside and gooey in the middle. Then the sun went down and the bush became very dark.",
            "Noah heard a strange <i>thump-thump</i> outside the tent. He grabbed his torch. “Dad,” he whispered, “something’s out there!”",
            "Dad shone his torch through the gap in the tent. Two shining eyes looked back at them. It was a kangaroo, chewing the grass as if it owned the campsite.",
            "Noah let out a long breath. He crawled out of the tent and lay on the picnic rug next to Dad. Above them, the sky was sprinkled with more stars than Noah had ever seen.",
            "“Can we come back next weekend?” he asked.",
            "Dad smiled. “Only if you help me with the tent poles.”"], [
            M("Where did Noah and Dad camp?", ["at the beach", "in the backyard", "near a river", "on a mountain"], 2),
            M("Why did Noah and Dad end up laughing?", ["The marshmallows burnt.", "The tent poles kept falling down.", "Dad told a joke.", "The kangaroo was funny."], 1),
            B("What made the <i>thump-thump</i> noise?", "a kangaroo", wide=True),
            M("“Noah let out a long breath” shows that Noah felt", ["angry.", "relieved.", "bored.", "hungry."], 1),
            M("Which words tell you the marshmallows were cooked well?", ["golden on the outside and gooey in the middle", "very dark", "sprinkled with stars", "as if it owned the campsite"], 0, ),
            L("Do you think Noah enjoyed camping? Give a reason from the story.", "Yes — he asked to come back next weekend.", "accept yes with any sensible reason from the story (e.g. he loved the stars)")]),
        ("Koalas", [
            "Koalas are Australian animals that live in eucalyptus, or gum, trees. People sometimes call them koala bears, but koalas are not bears at all. They are marsupials, which means the mothers carry their babies in a pouch.",
            "A baby koala is called a joey. When it is born it is only about the size of a jellybean. It crawls into its mother’s pouch and stays there for about six months while it grows.",
            "Koalas eat almost nothing except gum leaves. An adult can eat about half a kilogram of leaves every day. Gum leaves are tough and do not give much energy, so koalas sleep for up to 20 hours a day to save energy.",
            "Koalas have sharp claws and strong arms for climbing. Two of the fingers on each front paw are set apart from the others, a bit like thumbs. This helps them grip branches tightly.",
            "Sadly, koalas are in danger in many places, because their forest homes are being cleared and bushfires have burnt many trees."], [
            M("Koalas are", ["bears.", "birds.", "reptiles.", "marsupials."], 3),
            B("What is a baby koala called?", "a joey"),
            M("How big is a joey when it is born?", ["about the size of a jellybean", "about the size of a cat", "about half a kilogram", "about 20 centimetres long"], 0),
            M("Why do koalas sleep so much?", ["They are lazy.", "Gum leaves don’t give them much energy.", "They are awake all night hunting.", "It is too hot."], 1),
            L("How do the koala’s front paws help it?", "Two fingers are set apart like thumbs, which helps it grip branches (and sharp claws help it climb)."),
            M("Which sentence is an <b>opinion</b>, not a fact?", ["Koalas live in gum trees.", "Koalas are the cutest animals in the world.", "A baby koala is called a joey.", "Koalas have sharp claws."], 1)]),
    ],
    spelling=[S("I [herd] a loud bang outside.", "heard"), S("We [climed] to the top of the hill.", "climbed"),
              S("My [favrite] colour is blue.", "favourite"), S("Our team [one] the game on Saturday.", "won"),
              S("Put the cups away in the [kichen].", "kitchen"), S("The [cloun] made everyone laugh.", "clown")],
    grammar=[
        M("Which word is a <b>verb</b>? &nbsp;<i>Birds sing in the morning.</i>", ["Birds", "morning", "sing", "the"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>Lucas ____ his homework every night.</i>", ["do", "does", "doing", "done"], 1),
        B("Write the correct form of <b>catch</b>. &nbsp;<i>Yesterday I</i> {box} <i>the bus.</i>", "caught"),
        M("Which word is a <b>proper noun</b> and needs a capital letter?", ["city", "Sydney", "river", "teacher"], 1),
        B("One knife, two {box}", "knives"),
        M("Which word means the <b>same</b> as <b>furious</b>?", ["very angry", "very happy", "very fast", "very tired"], 0),
        M("What is the short way to write <b>it is</b>?", ["its", "its’", "it,s", "it’s"], 3),
        M("Which sentence tells about something that <b>already happened</b>?", ["I am eating lunch.", "I will eat lunch.", "I ate lunch.", "I eat lunch."], 2)],
    challenge=[
        B("<b>hand</b> is to <b>glove</b> as <b>foot</b> is to {box}", "sock (or shoe)", "what you wear on it"),
        B("Which is the <b>odd one out</b>? &nbsp;kangaroo &nbsp; koala &nbsp; wombat &nbsp; lion {box}", "lion", "the others are Australian animals"),
        B("One word fits both gaps. &nbsp;<i>A ____ flies at night. You hit a ball with a ____.</i> {box}", "bat"),
        B("Change the first letter of <b>BOOK</b> to make a word for a person who makes food. {box}", "COOK"),
        M("“Over the moon” means", ["very happy.", "up in space.", "very tired.", "jumping very high."], 0),
        L("Put the words in order to make a sentence. Use a capital letter and a full stop.<div class=\"jumble\">hungry &nbsp; very &nbsp; koala &nbsp; the &nbsp; was</div>", "The koala was very hungry.", "needs the capital letter and full stop")],
)

# ---------------------------------------------------------------- paper 6
PAPERS[6] = dict(
    passages=[
        ("The Missing Library Book", [
            "Ella had borrowed a book called <i>Dragons of the Deep</i> from the school library. It had a shiny gold cover and the best pictures she had ever seen. It was due back on Friday.",
            "On Thursday night, Ella looked for the book everywhere. It wasn’t on her bookshelf. It wasn’t under her bed. It wasn’t in her school bag.",
            "“When did you last have it?” asked Mum.",
            "Ella thought hard. “I read it in the bath on Tuesday … and then on the trampoline on Wednesday.”",
            "They searched the bathroom. Nothing. Then they went outside with a torch. There, under the trampoline, was a shiny gold corner poking out of the grass. Ella’s dog, Biscuit, was lying right next to it, wagging his tail.",
            "The book was a little damp, but there were no tooth marks. Ella dried it carefully and wrapped it in a plastic bag.",
            "On Friday she handed it to Mrs Lee, the librarian. “I think it had its own adventure,” said Ella, and Mrs Lee laughed."], [
            B("What was the name of the book?", "Dragons of the Deep", wide=True),
            M("When was the book due back?", ["Tuesday", "Wednesday", "Thursday", "Friday"], 3),
            M("Where did Ella <b>not</b> look on Thursday night?", ["on her bookshelf", "under her bed", "in the kitchen", "in her school bag"], 2),
            M("Why did Mum ask “When did you last have it?”", ["She was angry.", "to help Ella remember where it could be", "She wanted to read it.", "to find Biscuit"], 1),
            M("What helped them spot the book?", ["Biscuit barked.", "Mrs Lee rang.", "its shiny gold corner", "the bath water"], 2),
            L("What did Ella mean when she said “I think it had its own adventure”?", "She was joking that the book had been on a trip of its own — outside under the trampoline, next to the dog.", "accept any answer showing she was joking about where the book had been")]),
        ("How to Make a Paper Boat", [
            "<b>You will need:</b> one rectangle of paper (A4 is perfect) and a crayon.",
            "<b>Steps</b><ol style=\"margin:2px 0 6px;padding-left:22px\"><li>Fold the paper in half from top to bottom.</li><li>Fold it in half from side to side, then unfold it so there is a crease down the middle.</li><li>Fold the two top corners down to the middle crease to make a triangle, like a roof.</li><li>Fold the bottom strip up on each side.</li><li>Open the middle and press it flat into a diamond shape.</li><li>Fold the bottom corners of the diamond up to the top on both sides.</li><li>Open the middle again and press it flat into a diamond.</li><li>Gently pull the two top points apart. Your boat will pop open!</li></ol>",
            "<b>Tip:</b> Rub crayon all over the bottom of your boat. The wax helps to keep the water out."], [
            M("What do you need to make the boat?", ["scissors and glue", "a rectangle of paper and a crayon", "tape and string", "a stick and a leaf"], 1),
            M("What is the <b>first</b> step?", ["Fold the paper in half from top to bottom.", "Fold the top corners down.", "Pull the top points apart.", "Open the middle."], 0),
            B("What shape do you make when you open the middle and press it flat?", "a diamond"),
            M("Why does the tip say to rub crayon on the boat?", ["to colour it in", "to make it heavier", "to help keep the water out", "to make it easier to fold"], 2),
            B("How many steps are there?", "8"),
            M("This text was mostly written to", ["tell a story about boats.", "explain how to make something.", "persuade you to go sailing.", "describe the ocean."], 1)]),
    ],
    spelling=[S("The [libary] was very quiet.", "library"), S("We [wated] a long time for the bus.", "waited"),
              S("My dog [luvs] to play fetch.", "loves"), S("Do you [no] the answer?", "know"),
              S("The [sircus] came to our town.", "circus"), S("I have [allready] finished my book.", "already")],
    grammar=[
        M("Which word is an <b>adjective</b>? &nbsp;<i>Biscuit chewed the old shoe.</i>", ["Biscuit", "chewed", "old", "shoe"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>There ____ three books on the shelf.</i>", ["is", "are", "was", "be"], 1),
        B("Write the correct form of <b>write</b>. &nbsp;<i>Yesterday I</i> {box} <i>a letter.</i>", "wrote"),
        M("Which shows toys that belong to the <b>children</b>?", ["the childrens toys", "the children’s toys", "the childrens’ toys", "the children toys"], 1),
        B("Add <b>-ful</b> to <b>help</b> to finish the sentence. &nbsp;<i>Sara was very</i> {box}", "helpful"),
        M("Which sentence is a <b>command</b> (tells someone to do something)?", ["Shut the gate.", "Is the gate shut?", "The gate is shut.", "What a big gate!"], 0),
        M("Which word fits? &nbsp;<i>Ella and ____ went to the library.</i>", ["me", "I", "us", "her"], 1),
        M("Which joining word fits best? &nbsp;<i>We can play inside ____ outside.</i>", ["or", "because", "but", "so"], 0)],
    challenge=[
        B("<b>author</b> is to <b>book</b> as <b>artist</b> is to {box}", "painting (or picture / drawing)", "who makes what"),
        B("Which is the <b>odd one out</b>? &nbsp;whisper &nbsp; shout &nbsp; yell &nbsp; scream {box}", "whisper", "it is quiet; the others are loud"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___light &nbsp;&nbsp; ___shine &nbsp;&nbsp; ___flower &nbsp;&nbsp; {box}</div>", "sun", "sunlight, sunshine, sunflower"),
        B("Write a word that <b>sounds like</b> <i>night</i> but is spelt differently and means a soldier in armour. {box}", "knight"),
        M("“Hit the books” means", ["study hard.", "throw your books.", "tidy the bookshelf.", "fall asleep reading."], 0),
        L("Write a sentence that uses the word <b>because</b>.", "Any sensible sentence using “because”, with a capital letter and full stop.", "e.g. “I wore my coat because it was cold.”")],
)

# ---------------------------------------------------------------- paper 7
PAPERS[7] = dict(
    passages=[
        ("Ava and the Thunderstorm", [
            "Ava had never liked thunderstorms. When the sky turned dark grey, she would hide under her blanket and count the seconds until the next rumble.",
            "One summer evening, the power went out just as a storm rolled in. The house was suddenly silent and black. Ava’s little brother, Max, began to cry.",
            "Ava wanted to hide under her blanket, but Max needed her. She found the torch in the kitchen drawer, just where Gran always kept it, and sat beside him on the floor.",
            "“Want to know a trick?” she said. “When you see the lightning, count slowly until you hear the thunder. The bigger the number, the further away the storm is.”",
            "<i>Flash!</i> “One … two … three … four … five …” BOOM. A few minutes later — <i>flash</i> — they counted to eight. Then to eleven.",
            "“It’s going away!” Max cheered.",
            "By the time the lights flickered back on, Max was asleep on Ava’s shoulder. Ava realised she hadn’t been scared at all. She had been too busy being brave for someone else."], [
            M("What did Ava usually do in a thunderstorm?", ["hide under her blanket", "watch from the window", "go outside", "call Gran"], 0),
            M("Why was the house “silent and black”?", ["Everyone was asleep.", "The power went out.", "Max turned off the lights.", "It was midnight."], 1),
            B("Where did Ava find the torch?", "in the kitchen drawer", wide=True),
            M("What does counting between the lightning and the thunder tell you?", ["how loud the thunder is", "how long the rain will last", "how far away the storm is", "what time it is"], 2),
            M("They counted to 5, then 8, then 11. This shows the storm was", ["getting closer.", "moving away.", "staying still.", "getting stronger."], 1),
            L("Why wasn’t Ava scared this time?", "She was too busy looking after Max / being brave for him.")]),
        ("Every School Needs a Vegetable Garden", [
            "I believe every school should have its own vegetable garden.",
            "Firstly, a garden is a great place to learn. Students can measure how fast plants grow, discover which insects live in the soil and learn about the weather. Maths and science come alive outside the classroom!",
            "Secondly, growing vegetables helps children eat healthy food. Children who grow their own carrots and beans are much more likely to try them. Fresh vegetables taste better, too.",
            "Thirdly, gardening is good exercise and it helps people feel calm. Digging, carrying watering cans and pulling weeds keep our bodies moving, and being outside in the fresh air is relaxing.",
            "Some people say that a garden costs too much money. However, seeds are cheap, and families can give old tools and pots.",
            "For all these reasons, every school should start a vegetable garden today. Let’s get our hands dirty!"], [
            M("What is the writer trying to do?", ["tell a funny story", "convince readers that schools should have gardens", "explain how to grow carrots", "describe their own school"], 1),
            M("Which word does the writer use to begin the <b>second</b> reason?", ["However", "Firstly", "Thirdly", "Secondly"], 3),
            M("The writer says children who grow vegetables are", ["more likely to try them.", "less hungry.", "better at sport.", "more likely to buy them."], 0),
            L("Write one way a garden helps students learn.", "any one of: measuring how fast plants grow, finding insects in the soil, learning about the weather, maths and science"),
            M("What do some people say <b>against</b> school gardens?", ["They are boring.", "They cost too much money.", "They attract snakes.", "They take up the oval."], 1),
            M("“Let’s get our hands dirty!” means", ["Let’s stop washing our hands.", "Let’s play in the mud.", "Let’s start gardening.", "Let’s go painting."], 2)]),
    ],
    spelling=[S("The [thunda] was very loud.", "thunder"), S("I was [scard] of the dark.", "scared"),
              S("We [beleive] you can do it.", "believe"), S("The [whether] was sunny all week.", "weather"),
              S("My [sista] is older than me.", "sister"), S("We planted [carots] in the garden.", "carrots")],
    grammar=[
        M("Which word tells you <b>how</b> Max cheered? &nbsp;<i>Max cheered loudly at the end.</i>", ["Max", "cheered", "loudly", "end"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>My brother and I ____ scared of storms.</i>", ["is", "am", "are", "be"], 2),
        B("Write the correct form of <b>flicker</b>. &nbsp;<i>Last night the lights</i> {box}", "flickered"),
        M("Which sentence should end with an <b>exclamation mark (!)</b>?", ["What a loud boom", "Where is the torch", "I am in bed", "The rain stopped"], 0),
        B("One tooth, two {box}", "teeth"),
        M("Which word means the <b>same</b> as <b>terrified</b>?", ["a little worried", "calm", "very excited", "very frightened"], 3),
        M("Which sentence is punctuated correctly?", ["“Are you OK?” asked Ava.", "“Are you OK.” asked Ava?", "Are you OK? “asked Ava.”", "“Are you OK asked Ava?”"], 0),
        M("<i>Firstly, secondly</i> and <i>thirdly</i> are words used to", ["put ideas in order.", "describe colours.", "ask questions.", "show feelings."], 0)],
    challenge=[
        B("<b>day</b> is to <b>night</b> as <b>summer</b> is to {box}", "winter", "opposites"),
        B("Which is the <b>odd one out</b>? &nbsp;carrot &nbsp; bean &nbsp; pea &nbsp; apple {box}", "apple", "it is a fruit; the others are vegetables"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___storm &nbsp;&nbsp; ___bow &nbsp;&nbsp; ___coat &nbsp;&nbsp; {box}</div>", "rain", "rainstorm, rainbow, raincoat"),
        B("Swap the letters of <b>DROWS</b> around to make something a knight carries. {box}", "sword"),
        M("“I’m feeling under the weather” means", ["I feel sick.", "I am out in the rain.", "I am under an umbrella.", "I am very cold."], 0),
        L("Write <b>one more reason</b> why schools should have a vegetable garden.", "Any sensible reason written as a sentence.", "e.g. “Students can share the food with families.”")],
)

# ---------------------------------------------------------------- paper 8
PAPERS[8] = dict(
    passages=[
        ("The Lighthouse Cat", [
            "On a rocky island at the edge of the sea stood a tall white lighthouse. Old Mr Finn lived at the bottom, and his ginger cat, Pepper, liked to sleep at the very top.",
            "Every evening, Mr Finn climbed 103 stairs to switch on the great lamp. Its beam swept across the dark water, warning ships to keep away from the rocks. Pepper always followed and watched him press the big red button.",
            "One stormy night, Mr Finn slipped on the wet stairs and hurt his ankle. He could not climb. The lamp stayed dark, and far out at sea a fishing boat was heading straight for the rocks.",
            "Pepper looked at Mr Finn. Then she raced up all 103 stairs. At the top, she leapt onto the table and pressed her paw down on the big red button.",
            "The lamp blazed. The boat turned just in time.",
            "The next morning, the grateful fishermen brought Mr Finn a bag of oranges and Pepper a whole fish. Mr Finn laughed. “I always said you were the smartest one on this island.”"], [
            B("How many stairs are in the lighthouse?", "103"),
            M("What is the job of the lighthouse lamp?", ["to warn ships to keep away from the rocks", "to light up Mr Finn’s house", "to help fishermen catch fish", "to keep Pepper warm"], 0),
            M("Why couldn’t Mr Finn switch on the lamp?", ["He was asleep.", "He hurt his ankle.", "The power was out.", "He was out fishing."], 1),
            M("How did Pepper know which button to press?", ["Mr Finn told her.", "It was the only button.", "A fisherman showed her.", "She had watched Mr Finn press it every night."], 3),
            M("Which word best describes Pepper?", ["lazy", "clever", "grumpy", "shy"], 1),
            L("How did the fishermen say thank you?", "They brought Mr Finn a bag of oranges and gave Pepper a whole fish.")]),
        ("The Great Barrier Reef", [
            "The Great Barrier Reef lies off the coast of Queensland, in north-eastern Australia. It is the largest coral reef system in the world — so large that it can be seen from space.",
            "Coral may look like colourful rocks or plants, but it is really made of millions of tiny animals called polyps. Each polyp builds a hard skeleton around itself. Over thousands of years, these skeletons pile up to form a reef.",
            "The reef is home to an amazing number of living things, including more than 1500 kinds of fish, six kinds of sea turtles, and many dolphins, sharks and whales.",
            "Corals get their bright colours from tiny plants called algae that live inside them. When the water gets too warm, the coral pushes the algae out and turns white. This is called coral bleaching. If the water stays warm for too long, the coral can die.",
            "People can help protect the reef by not leaving rubbish on beaches, using less energy, and never touching or standing on coral when they snorkel."], [
            M("Where is the Great Barrier Reef?", ["off the coast of Queensland", "in the middle of Australia", "near Tasmania", "in New Zealand"], 0),
            M("Coral is made of", ["rocks.", "plants.", "tiny animals called polyps.", "sand."], 2),
            B("How many kinds of sea turtles live on the reef?", "six (6)"),
            M("What causes coral bleaching?", ["too much rubbish", "water that is too warm", "too many fish", "too much sunlight on the sand"], 1),
            L("Write <b>two</b> ways people can help protect the reef.", "any two of: not leaving rubbish on beaches, using less energy, not touching or standing on coral"),
            M("In the last paragraph, the word <b>protect</b> means", ["keep safe.", "visit.", "break.", "paint."], 0)]),
    ],
    spelling=[S("The [ocian] was calm and blue.", "ocean"), S("Pepper is a very [cleva] cat.", "clever"),
              S("Dad climbed up the [laddar].", "ladder"), S("I have [nevver] seen a whale.", "never"),
              S("We built the sandcastle [togetha].", "together"), S("The fishermen [brort] some oranges.", "brought")],
    grammar=[
        M("Which word is a <b>noun</b>? &nbsp;<i>The ginger cat climbed quickly.</i>", ["ginger", "cat", "climbed", "quickly"], 1),
        M("Which word correctly completes the sentence? &nbsp;<i>The fishermen ____ very grateful.</i>", ["was", "is", "were", "am"], 2),
        B("Write the correct form of <b>fly</b>. &nbsp;<i>Yesterday the bird</i> {box} <i>away.</i>", "flew"),
        M("Which sentence uses capital letters and punctuation correctly?", ["Mr Finn has a cat called Pepper.", "mr Finn has a cat called pepper.", "Mr finn has a cat called Pepper", "Mr Finn has a Cat called pepper."], 0),
        B("One wolf, two {box}", "wolves"),
        M("Which word means the <b>opposite</b> of <b>dark</b>?", ["black", "bright", "night", "cold"], 1),
        M("Which word fits? &nbsp;<i>Mr Finn hurt ____ ankle.</i>", ["his", "him", "he", "hers"], 0),
        M("Which joining word fits best? &nbsp;<i>The lamp was dark ____ Mr Finn was hurt.</i>", ["because", "but", "or", "until"], 0)],
    challenge=[
        B("<b>cat</b> is to <b>kitten</b> as <b>sheep</b> is to {box}", "lamb", "grown-up animal → baby"),
        B("Which is the <b>odd one out</b>? &nbsp;shark &nbsp; dolphin &nbsp; whale &nbsp; eagle {box}", "eagle", "it is a bird; the others live in the sea"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___shell &nbsp;&nbsp; ___weed &nbsp;&nbsp; ___horse &nbsp;&nbsp; {box}</div>", "sea", "seashell, seaweed, seahorse"),
        B("A number is hidden inside one of the words. Find it. &nbsp;<i>Mr Finn often sat by the sea.</i> {box}", "ten", "of<u>ten</u>"),
        M("“Keep an eye on the baby” means", ["watch the baby carefully.", "touch the baby’s eye.", "wink at the baby.", "ignore the baby."], 0),
        L("Join these two sentences into one, using <b>and</b>.<div class=\"jumble\">Pepper ran up the stairs. Pepper pressed the button.</div>", "Pepper ran up the stairs and pressed the button.", "also accept “…and she pressed the button.”")],
)

# ---------------------------------------------------------------- paper 9
PAPERS[9] = dict(
    passages=[
        ("The Rainy Day <small style=\"font-weight:400\">(a poem)</small>", [
            "<div class=\"poem\">Pitter-patter on the roof,<br>The raindrops start to fall.<br>The puddles grow outside the door,<br>The gutters gurgle and call.</div>",
            "<div class=\"poem\">I pull my yellow raincoat on,<br>My boots are shiny red.<br>I splash and stomp through every pool<br>While Mum stays warm in bed.</div>",
            "<div class=\"poem\">The ducks go paddling down the path,<br>The worms come up to play.<br>The garden drinks and drinks and drinks<br>Upon this rainy day.</div>",
            "<div class=\"poem\">And when the clouds roll far away<br>And sun comes peeking through,<br>A rainbow stretches over town<br>In every shining hue.</div>"], [
            M("What colour are the boots?", ["yellow", "red", "blue", "green"], 1),
            M("Which two words from the poem <b>rhyme</b>?", ["fall / call", "roof / door", "play / path", "red / boots"], 0),
            B("Who stays warm in bed?", "Mum"),
            M("“The garden drinks and drinks and drinks” means", ["the garden wants some juice.", "the plants are soaking up lots of rain.", "someone is watering the garden.", "the garden is full of cups."], 1),
            M("The word <b>pitter-patter</b>", ["describes a colour.", "means a big storm.", "sounds like the noise it describes.", "is a type of shoe."], 2),
            M("What happens at the end of the poem?", ["It starts to snow.", "A rainbow appears.", "The ducks fly away.", "The child goes to bed."], 1)]),
        ("Our Moon", [
            "The Moon is Earth’s closest neighbour in space. It is about 384 000 kilometres away. If you could drive there in a car, the trip would take around six months!",
            "The Moon does not make its own light. It shines because sunlight bounces off it. As the Moon travels around the Earth, we see different amounts of its sunny side, so the Moon seems to change shape. These shapes are called phases. They include the full moon, the half moon and the thin crescent moon.",
            "The Moon takes about 27 days to travel once around the Earth.",
            "There is no air or water on the Moon, so nothing can live there. Its surface is covered in grey dust and rocks, and it has thousands of round holes called craters. These were made by space rocks crashing into it.",
            "In 1969, astronaut Neil Armstrong became the first person to walk on the Moon. Because there is no wind or rain on the Moon, his footprints are probably still there today."], [
            M("Why does the Moon shine?", ["It is on fire.", "Sunlight bounces off it.", "It has lights on it.", "It is made of glass."], 1),
            B("What are the different shapes of the Moon called?", "phases"),
            M("How long does the Moon take to travel once around the Earth?", ["about 1 day", "about 7 days", "about 27 days", "about 6 months"], 2),
            M("What made the craters?", ["astronauts", "space rocks crashing into it", "volcanoes", "strong winds"], 1),
            L("Why are Neil Armstrong’s footprints probably still on the Moon?", "There is no wind or rain on the Moon to wipe them away."),
            M("Which sentence is <b>not</b> true, according to the text?", ["The Moon has craters.", "There is no air on the Moon.", "The Moon makes its own light.", "The Moon is about 384 000 km away."], 2)]),
    ],
    spelling=[S("We read a [poam] about the rain.", "poem"), S("We [splashd] in the puddles.", "splashed"),
              S("The sun came [thru] the clouds.", "through"), S("The full moon was very [brite].", "bright"),
              S("Today we [lernt] about space.", "learnt (or learned)"), S("My new boots are [shiney].", "shiny")],
    grammar=[
        M("Which word is an <b>adjective</b>? &nbsp;<i>I wore my yellow raincoat.</i>", ["I", "wore", "yellow", "raincoat"], 2),
        M("Which word correctly completes the sentence? &nbsp;<i>The ducks ____ along the path yesterday.</i>", ["paddle", "paddles", "paddled", "paddling"], 2),
        B("Write the correct form of <b>shine</b>. &nbsp;<i>Last night the Moon</i> {box} <i>brightly.</i>", "shone"),
        M("Which sentence should end with a <b>question mark</b>?", ["Is the Moon far away", "The Moon is far away", "Look at the Moon", "What a bright Moon"], 0),
        B("One goose, two {box}", "geese"),
        M("Which word means the <b>same</b> as <b>gleaming</b>?", ["dull", "shining", "damp", "noisy"], 1),
        B("Write the short form of <b>we are</b>. {box}", "we’re"),
        M("Which word needs a capital letter? &nbsp;<i>On monday we went to the park.</i>", ["we", "monday", "went", "park"], 1)],
    challenge=[
        B("<b>glove</b> is to <b>hand</b> as <b>boot</b> is to {box}", "foot"),
        B("Which is the <b>odd one out</b>? &nbsp;drizzle &nbsp; shower &nbsp; downpour &nbsp; sunshine {box}", "sunshine", "the others are kinds of rain"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___fish &nbsp;&nbsp; ___light &nbsp;&nbsp; ___dust &nbsp;&nbsp; {box}</div>", "star", "starfish, starlight, stardust"),
        B("Change the first letter of <b>RAIN</b> to make a word that means <b>hurt</b>. {box}", "PAIN"),
        M("“Once in a blue moon” means", ["very rarely.", "every night.", "when you are sad.", "at bedtime."], 0),
        L("Write a word that <b>rhymes</b> with <b>day</b>, then use it in a sentence.", "e.g. play / say / way / stay in a sensible sentence", "1 mark: rhyming word used correctly in a sentence")],
)

# ---------------------------------------------------------------- paper 10
PAPERS[10] = dict(
    passages=[
        ("The Inventors’ Fair", [
            "Kai had been working on his invention for three weeks. It was a machine that watered plants while his family was away. It was made from an old plastic bottle, a long piece of string and a timer from the kitchen.",
            "On the morning of the school inventors’ fair, Kai carried his machine carefully to the hall. Then disaster struck. As he put it on the table, the bottle cracked and water leaked everywhere.",
            "Kai felt his face go hot. All around him, other students were showing off flashing lights and robot arms. His machine was a puddle.",
            "“Don’t panic,” said his friend Priya. “What do you need?”",
            "“Another bottle,” said Kai. Priya ran to the canteen and came back with an empty juice bottle. Together they rebuilt the machine just as the judges arrived.",
            "Kai explained how the string soaked up water and slowly dripped it onto the plant. The judges watched a drop fall onto the soil.",
            "Kai didn’t win first place, but he won the prize for Best Problem Solver. He asked if Priya could come up on stage with him. “I couldn’t have fixed it without her,” he said."], [
            M("What was Kai’s invention for?", ["watering plants", "feeding the dog", "making flashing lights", "cleaning the hall"], 0),
            M("Which was <b>not</b> part of Kai’s machine?", ["a plastic bottle", "a long piece of string", "a kitchen timer", "a robot arm"], 3),
            L("What went wrong when Kai got to the fair?", "The bottle cracked and the water leaked everywhere."),
            M("“Kai felt his face go hot” shows that he felt", ["sunburnt.", "proud.", "embarrassed.", "sleepy."], 2),
            B("Where did Priya find a new bottle?", "the canteen", wide=True),
            M("Why did Kai want Priya on stage with him?", ["She won first place.", "She helped him fix his machine.", "She was one of the judges.", "She was scared."], 1)]),
        ("A Letter to the Mayor", [
            "Dear Mayor Jones,",
            "My name is Ruby and I am in Year 3 at Hillside Public School. I am writing to ask you to build a bike path along Creek Road.",
            "At the moment there is no safe way to ride to our school. Creek Road is busy with cars and trucks, and the footpath is narrow and full of cracks. My mum says it is too dangerous for me to ride, so she drives me, even though we live close by.",
            "A bike path would let more children ride to school. This would mean fewer cars on the road in the morning, less pollution and healthier kids. It would also be great for families who like to ride on weekends.",
            "I asked 50 students at my school, and 42 of them said they would ride to school if there was a bike path.",
            "Please think about building a bike path on Creek Road. It would make our town safer, cleaner and happier.",
            "Yours sincerely,<br>Ruby Martin"], [
            M("Who is the letter written to?", ["Ruby’s mum", "Mayor Jones", "the school principal", "the students"], 1),
            M("What does Ruby want?", ["a new school", "a bigger car park", "a bike path along Creek Road", "a new playground"], 2),
            B("How many students said they would ride to school if there was a bike path?", "42"),
            L("Why does Ruby’s mum drive her to school?", "Creek Road is too dangerous to ride on — it is busy and the footpath is narrow and cracked."),
            M("Which is <b>not</b> a reason Ruby gives for a bike path?", ["fewer cars", "less pollution", "healthier kids", "cheaper bikes"], 3),
            M("“Yours sincerely” is used to", ["start a letter.", "end a letter.", "ask a question.", "give a reason."], 1)]),
    ],
    spelling=[S("The [machene] was made of a bottle.", "machine"), S("Kai felt [wurried] about the fair.", "worried"),
              S("We need to [rite] a letter.", "write"), S("It is [dangerus] to ride on the road.", "dangerous"),
              S("I [whould] like a bike path please.", "would"), S("The [juges] watched carefully.", "judges")],
    grammar=[
        M("Which word is a <b>verb</b>? &nbsp;<i>Priya ran to the canteen.</i>", ["Priya", "ran", "canteen", "the"], 1),
        M("Which word correctly completes the sentence? &nbsp;<i>Kai and Priya ____ good friends.</i>", ["is", "are", "was", "am"], 1),
        B("Write the correct form of <b>build</b>. &nbsp;<i>Yesterday we</i> {box} <i>a machine.</i>", "built"),
        M("Which is the correct way to start a letter?", ["dear mayor jones", "Dear, Mayor Jones", "Dear Mayor Jones,", "dear Mayor jones."], 2),
        B("One family, two {box}", "families"),
        M("Which word means the <b>opposite</b> of <b>narrow</b>?", ["thin", "long", "short", "wide"], 3),
        M("What is the short way to write <b>should not</b>?", ["shouldn’t", "should’nt", "shouldnt", "shoudn’t"], 0),
        M("Which word fits best? &nbsp;<i>A bike path would make the road ____ than it is now.</i>", ["safe", "safer", "safest", "more safer"], 1)],
    challenge=[
        B("<b>doctor</b> is to <b>hospital</b> as <b>teacher</b> is to {box}", "school", "where each one works"),
        B("Which is the <b>odd one out</b>? &nbsp;bike &nbsp; car &nbsp; bus &nbsp; house {box}", "house", "the others are ways to travel"),
        B("Which word can go in front of <b>all three</b> to make new words? <div class=\"big\">___ground &nbsp;&nbsp; ___time &nbsp;&nbsp; ___ful &nbsp;&nbsp; {box}</div>", "play", "playground, playtime, playful"),
        B("Swap the letters of <b>HEART</b> around to make the name of our planet. {box}", "Earth"),
        M("“Put your thinking cap on” means", ["think hard about something.", "wear a hat.", "go to sleep.", "forget something."], 0),
        L("Write <b>one more reason</b> why a town should build bike paths.", "Any sensible reason written as a sentence.", "e.g. “Riding is fun and saves money on petrol.”")],
)
