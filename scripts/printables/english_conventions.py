"""NAPLAN-style Conventions of Language papers (English papers 2, 6, 10, 14, 18).

Each paper: 12 spelling questions (three styles) + 20 grammar & punctuation questions,
one from each of the 20 GRAMMAR categories. Paper k (0-4) uses item k of every list,
so no item repeats across papers. The correct option is listed first in multiple choice.
"""
from english_q import B, M, S

# style A: the underlined word is wrong — write it correctly (6 per paper)
SPELL_A = [
    S("My best [freind] lives next door.", "friend"), S("We had pancakes for [brekfast].", "breakfast"),
    S("My sister is [diffrent] from me.", "different"), S("Can you [beleive] it snowed?", "believe"),
    S("The puppy was [asleap] in its basket.", "asleep"), S("Mum [rememberd] my hat at the last minute.", "remembered"),
    S("We are going to the zoo [tomorow].", "tomorrow"), S("The movie was [realy] funny.", "really"),
    S("My [favrite] colour is blue.", "favourite"), S("Please [rite] your name at the top.", "write"),
    S("There was a loud [nock] at the door.", "knock"), S("We waited for a [minit] at the crossing.", "minute"),
    S("The library is [quite] in the morning.", "quiet"), S("She [cought] the ball with one hand.", "caught"),
    S("He [laffed] at the funny clown.", "laughed"), S("We walked [thru] the park.", "through"),
    S("I have [enuff] money for an ice cream.", "enough"), S("The shop was very [bizzy] today.", "busy"),
    S("My birthday is in [Febuary].", "February"), S("We have sport every [Wensday].", "Wednesday"),
    S("I [herd] a bird singing.", "heard"), S("Put on warm [cloths] before you go out.", "clothes"),
    S("She [desided] to wear her red dress.", "decided"), S("We sailed to a small [iland].", "island"),
    S("Can you guess the [anser]?", "answer"), S("The road was long and [strate].", "straight"),
    S("I ate the [hole] apple.", "whole"), S("We stayed up [untill] nine o’clock.", "until"),
    S("He [offen] walks his dog after dinner.", "often"), S("The cake was cut into eight [peaces].", "pieces"),
]

# style B: which word is spelt correctly? (3 per paper)
SPELL_B = [
    ["beautiful", "beutiful", "beautifull", "butiful"], ["because", "becuase", "becos", "becaus"], ["people", "peeple", "poeple", "peopel"],
    ["school", "skool", "shcool", "scool"], ["chocolate", "choclate", "chocolat", "chockolate"], ["surprise", "suprise", "surprize", "serprise"],
    ["library", "libary", "liberry", "librery"], ["although", "allthough", "altho", "althow"], ["early", "erly", "earley", "urly"],
    ["everyone", "everywun", "evryone", "everyon"], ["finally", "finaly", "finnally", "finelly"], ["guess", "gess", "guss", "gues"],
    ["Saturday", "Saterday", "Satuday", "Saturdy"], ["animal", "aminal", "anamal", "animle"], ["happened", "hapened", "happend", "happind"],
]

# style C: find the misspelt word in the sentence (no underline) and write it correctly (3 per paper)
SPELL_C = [
    ("We went to the beech on a hot day.", "beech", "beach"), ("My brother is older then me.", "then", "than"),
    ("The dog wagged it’s tail.", "it’s", "its"), ("I want too go to the park.", "too", "to"),
    ("Thier car is red.", "Thier", "Their"), ("We saw a huge wale at the aquarium.", "wale", "whale"),
    ("She wore a pretty dress to the partey.", "partey", "party"), ("Our teacher red us a story.", "red", "read"),
    ("The sun was very brite today.", "brite", "bright"), ("I lost my favourite jumper at schol.", "schol", "school"),
    ("We played footy untill dark.", "untill", "until"), ("He tryed his best in the race.", "tryed", "tried"),
    ("My nana makes the best cookys.", "cookys", "cookies"), ("We watched the fish swiming in the tank.", "swiming", "swimming"),
    ("Please be carefull with the scissors.", "carefull", "careful"),
]

# 20 categories x 5 items: paper k uses item k of each category
GRAMMAR = {
    "noun": [
        M("Which word is a <b>noun</b>? &nbsp;<i>The tall girl kicked the ball.</i>", ["ball", "tall", "kicked", "the"], 0),
        M("Which word is a <b>noun</b>? &nbsp;<i>A fluffy kitten slept quietly.</i>", ["kitten", "fluffy", "slept", "quietly"], 0),
        M("Which word is a <b>noun</b>? &nbsp;<i>We swam happily in the cold lake.</i>", ["lake", "swam", "happily", "cold"], 0),
        M("Which word is a <b>proper noun</b> (needs a capital letter)?", ["Melbourne", "city", "river", "teacher"], 0),
        M("Which word is a <b>noun</b>? &nbsp;<i>The noisy crowd cheered loudly.</i>", ["crowd", "noisy", "cheered", "loudly"], 0)],
    "verb": [
        M("Which word is a <b>verb</b> (doing word)? &nbsp;<i>The brown horse galloped across the field.</i>", ["galloped", "brown", "horse", "field"], 0),
        M("Which word is a <b>verb</b>? &nbsp;<i>My grandpa builds wooden boats.</i>", ["builds", "grandpa", "wooden", "boats"], 0),
        M("Which word is a <b>verb</b>? &nbsp;<i>The tiny bird sang sweetly.</i>", ["sang", "tiny", "bird", "sweetly"], 0),
        M("Which word is a <b>verb</b>? &nbsp;<i>Mia painted a bright picture.</i>", ["painted", "Mia", "bright", "picture"], 0),
        M("Which word is a <b>verb</b>? &nbsp;<i>Our class visited the old museum.</i>", ["visited", "class", "old", "museum"], 0)],
    "adjective": [
        M("Which word is an <b>adjective</b> (describing word)? &nbsp;<i>The shiny car drove away.</i>", ["shiny", "car", "drove", "away"], 0),
        M("Which word is an <b>adjective</b>? &nbsp;<i>We ate juicy watermelon.</i>", ["juicy", "ate", "watermelon", "We"], 0),
        M("Which word is an <b>adjective</b>? &nbsp;<i>A huge wave crashed on the beach.</i>", ["huge", "wave", "crashed", "beach"], 0),
        M("Which word is an <b>adjective</b>? &nbsp;<i>The baby wore soft socks.</i>", ["soft", "baby", "wore", "socks"], 0),
        M("Which word is an <b>adjective</b>? &nbsp;<i>Leo told a funny joke.</i>", ["funny", "Leo", "told", "joke"], 0)],
    "adverb": [
        M("Which word tells <b>how</b> she sang? &nbsp;<i>She sang softly to the baby.</i>", ["softly", "sang", "baby", "She"], 0),
        M("Which word is an <b>adverb</b>? &nbsp;<i>The tortoise moved slowly.</i>", ["slowly", "tortoise", "moved", "The"], 0),
        M("Which word tells <b>when</b>? &nbsp;<i>We will go to the beach tomorrow.</i>", ["tomorrow", "beach", "go", "We"], 0),
        M("Which word is an <b>adverb</b>? &nbsp;<i>Sam quickly ate his lunch.</i>", ["quickly", "Sam", "ate", "lunch"], 0),
        M("Which word tells <b>where</b>? &nbsp;<i>The children played outside.</i>", ["outside", "children", "played", "The"], 0)],
    "pronoun": [
        M("Which word fits? &nbsp;<i>Ella lost ____ hat at the park.</i>", ["her", "she", "hers", "herself"], 0),
        M("Which word fits? &nbsp;<i>Tom and ____ went to the shops.</i>", ["I", "me", "us", "him"], 0, "take away “Tom and”: “I went” sounds right"),
        M("Which word fits? &nbsp;<i>The dogs wagged ____ tails.</i>", ["their", "there", "they’re", "them"], 0),
        M("Which word fits? &nbsp;<i>Give the book to ____, please.</i>", ["me", "I", "my", "mine"], 0),
        M("Which word fits? &nbsp;<i>The cat licked ____ paw.</i>", ["its", "it’s", "it", "its’"], 0)],
    "agreement": [
        M("Which word fits? &nbsp;<i>The children ____ playing outside.</i>", ["are", "is", "was", "be"], 0),
        M("Which word fits? &nbsp;<i>My brother ____ his homework every night.</i>", ["does", "do", "doing", "done"], 0),
        M("Which word fits? &nbsp;<i>There ____ three apples in the bowl.</i>", ["are", "is", "was", "be"], 0),
        M("Which word fits? &nbsp;<i>Each of the girls ____ a ribbon.</i>", ["has", "have", "having", "are"], 0, "each = one at a time"),
        M("Which word fits? &nbsp;<i>The birds ____ singing yesterday.</i>", ["were", "was", "is", "be"], 0)],
    "past": [
        B("Write the correct form of <b>swim</b>. &nbsp;<i>Yesterday I</i> {box} <i>in the pool.</i>", "swam"),
        B("Write the correct form of <b>catch</b>. &nbsp;<i>Last week I</i> {box} <i>a big fish.</i>", "caught"),
        B("Write the correct form of <b>bring</b>. &nbsp;<i>Yesterday Mum</i> {box} <i>a cake to school.</i>", "brought"),
        B("Write the correct form of <b>write</b>. &nbsp;<i>Last night I</i> {box} <i>a letter.</i>", "wrote"),
        B("Write the correct form of <b>think</b>. &nbsp;<i>Yesterday I</i> {box} <i>it would rain.</i>", "thought")],
    "plural": [
        B("One mouse, two {box}", "mice"), B("One child, two {box}", "children"), B("One knife, two {box}", "knives"),
        B("One tooth, two {box}", "teeth"), B("One box, two {box}", "boxes")],
    "possession": [
        M("Which shows a bike that belongs to <b>Ben</b>?", ["Ben’s bike", "Bens bike", "Bens’ bike", "Ben,s bike"], 0),
        M("Which shows toys that belong to <b>the children</b>?", ["the children’s toys", "the childrens toys", "the childrens’ toys", "the children toys"], 0),
        M("Which sentence is correct?", ["The dog’s bowl is empty.", "The dogs bowl is empty.", "The dogs’s bowl is empty.", "The dog,s bowl is empty."], 0),
        M("Which shows a hat that belongs to <b>Mia</b>?", ["Mia’s hat", "Mias hat", "Mias’ hat", "Mia hat’s"], 0),
        M("Which sentence is correct?", ["My sister’s room is tidy.", "My sisters room is tidy.", "My sister’s room’s tidy.", "My sisters’s room is tidy."], 0)],
    "contraction": [
        M("What is the short way to write <b>do not</b>?", ["don’t", "dont", "do’nt", "doesn’t"], 0),
        B("Write the short form of <b>we are</b>. {box}", "we’re"),
        M("What is the short way to write <b>could not</b>?", ["couldn’t", "could’nt", "couldnt", "coudn’t"], 0),
        B("Write the short form of <b>I will</b>. {box}", "I’ll"),
        M("What does <b>they’re</b> mean?", ["they are", "their", "there", "they were"], 0)],
    "capitals": [
        M("Which sentence uses capital letters correctly?", ["My dog Max lives in Perth.", "my dog Max lives in Perth.", "My Dog max lives in perth.", "My dog max Lives in Perth."], 0),
        M("Which word needs a capital letter? &nbsp;<i>On friday we went to the pool.</i>", ["friday", "we", "went", "pool"], 0),
        M("Which sentence is correct?", ["Next Monday is Anzac Day.", "next monday is anzac day.", "Next monday is Anzac day.", "next Monday is anzac Day."], 0),
        M("Which word needs a capital letter? &nbsp;<i>Our class wrote to mrs lee.</i>", ["mrs lee (both words)", "class", "wrote", "our"], 0),
        M("Which sentence uses capital letters correctly?", ["Sam and I visited Sydney in July.", "sam and I visited Sydney in July.", "Sam and i visited Sydney in July.", "Sam and I visited sydney in july."], 0)],
    "endmark": [
        M("Which sentence should end with a <b>question mark</b>?", ["Where is my bag", "I found my bag", "Put your bag here", "What a heavy bag"], 0),
        M("Which sentence should end with an <b>exclamation mark</b>?", ["Watch out for the car", "The car is red", "Is that your car", "We have a car"], 0),
        M("Which sentence is a <b>command</b>?", ["Close the door.", "The door is closed.", "Is the door closed?", "What a big door!"], 0),
        M("Which sentence is punctuated correctly?", ["Can we go to the park?", "Can we go to the park.", "can we go to the park?", "Can we go to the park!?"], 0),
        M("Which sentence is a <b>statement</b>?", ["Koalas live in gum trees.", "Do koalas live in trees?", "Look at that koala!", "Feed the koala."], 0)],
    "commas": [
        M("Which sentence uses commas correctly?", ["I packed a hat, a towel, sunscreen and a drink.", "I packed a hat a towel, sunscreen and a drink.", "I packed, a hat a towel sunscreen and a drink.", "I packed a hat, a towel sunscreen, and, a drink."], 0),
        M("Which sentence uses commas correctly?", ["We saw lions, tigers and bears.", "We saw lions tigers, and bears.", "We saw, lions tigers and bears.", "We saw lions, tigers, and, bears."], 0),
        M("Which sentence uses a comma correctly?", ["After lunch, we played cricket.", "After, lunch we played cricket.", "After lunch we, played cricket.", "After lunch we played, cricket."], 0),
        M("Which sentence uses commas correctly?", ["Red, blue and yellow are my favourite colours.", "Red blue, and yellow are my favourite colours.", "Red, blue, and, yellow are my favourite colours.", "Red blue and, yellow are my favourite colours."], 0),
        M("Which sentence uses commas correctly?", ["Mum bought apples, pears, grapes and plums.", "Mum bought apples pears grapes, and plums.", "Mum, bought apples pears grapes and plums.", "Mum bought, apples, pears grapes and plums."], 0)],
    "speech": [
        M("Which sentence uses speech marks correctly?", ["“Come here,” said Dad.", "“Come here, said Dad.”", "Come here, “said Dad.”", "“Come” here, said Dad."], 0),
        M("Which sentence is punctuated correctly?", ["“Are you OK?” asked Ava.", "“Are you OK.” asked Ava?", "Are you OK? “asked Ava.”", "“Are you OK asked Ava?”"], 0),
        M("Which sentence uses speech marks correctly?", ["Tom shouted, “I won!”", "Tom shouted, “I won”!", "Tom “shouted, I won!”", "“Tom shouted, I won!”"], 0),
        M("Which sentence is punctuated correctly?", ["“Let’s go to the beach,” said Mum.", "“Let’s go to the beach, said Mum.”", "Let’s go to the beach, “said Mum.”", "“Let’s go to the beach” said Mum,"], 0),
        M("Which part of the sentence should be inside speech marks? &nbsp;<i>Leo whispered I can see a possum.</i>", ["I can see a possum", "Leo whispered", "whispered I can", "a possum"], 0)],
    "conjunction": [
        M("Which joining word fits best? &nbsp;<i>I wanted to play outside ____ it was raining.</i>", ["but", "because", "so", "or"], 0),
        M("Which joining word fits best? &nbsp;<i>I was hungry, ____ I made a sandwich.</i>", ["so", "but", "because", "or"], 0),
        M("Which joining word fits best? &nbsp;<i>We stayed inside ____ it was too hot.</i>", ["because", "but", "or", "until"], 0),
        M("Which joining word fits best? &nbsp;<i>Would you like juice ____ water?</i>", ["or", "but", "so", "because"], 0),
        M("Which joining word fits best? &nbsp;<i>Wait here ____ the bell rings.</i>", ["until", "but", "or", "so"], 0)],
    "preposition": [
        M("Which word fits? &nbsp;<i>The cat is hiding ____ the bed.</i>", ["under", "happy", "quickly", "and"], 0),
        M("Which word fits? &nbsp;<i>We walked ____ the bridge to the other side.</i>", ["across", "slowly", "big", "but"], 0),
        M("Which word fits? &nbsp;<i>The picture is hanging ____ the wall.</i>", ["on", "in", "at", "to"], 0),
        M("Which word fits? &nbsp;<i>My birthday is ____ June.</i>", ["in", "on", "at", "by"], 0),
        M("Which word fits? &nbsp;<i>The bus stops ____ the school gate.</i>", ["at", "in", "on", "of"], 0)],
    "homophone": [
        M("Which word fits? &nbsp;<i>We put our bags over ____.</i>", ["there", "their", "they’re", "theyre"], 0),
        M("Which word fits? &nbsp;<i>I ate ____ much cake!</i>", ["too", "to", "two", "tow"], 0),
        M("Which word fits? &nbsp;<i>What will you ____ to the party?</i>", ["wear", "where", "were", "ware"], 0),
        M("Which word fits? &nbsp;<i>The wind ____ the leaves off the tree.</i>", ["blew", "blue", "bloo", "blewe"], 0),
        M("Which word fits? &nbsp;<i>I would like a ____ of cake.</i>", ["piece", "peace", "peice", "pease"], 0)],
    "compare": [
        M("Which word fits best? &nbsp;<i>My dog is ____ than your dog.</i>", ["bigger", "big", "biggest", "more big"], 0),
        M("Which word fits best? &nbsp;<i>That was the ____ day of the year.</i>", ["hottest", "hotter", "hot", "most hot"], 0),
        M("Which word fits best? &nbsp;<i>This book is ____ than the last one.</i>", ["better", "gooder", "best", "more good"], 0),
        M("Which word fits best? &nbsp;<i>Mia is the ____ runner in our class.</i>", ["fastest", "faster", "fast", "most fast"], 0),
        M("Which word fits best? &nbsp;<i>A bike is ____ than a car.</i>", ["slower", "slowest", "slow", "more slower"], 0)],
    "affix": [
        B("Add a beginning to <b>happy</b> to make a word that means <i>not happy</i>. {box}", "unhappy"),
        M("Which word means <i>without care</i>?", ["careless", "careful", "caring", "cared"], 0),
        M("Which word means <i>to read again</i>?", ["reread", "unread", "readful", "misread"], 0),
        B("Add <b>-ful</b> to <b>help</b> to finish the sentence. &nbsp;<i>Sara was very</i> {box}", "helpful"),
        M("Which word means <i>not kind</i>?", ["unkind", "kindly", "kindness", "rekind"], 0)],
    "wordmeaning": [
        M("Which word means the <b>same</b> as <b>enormous</b>?", ["huge", "tiny", "noisy", "gentle"], 0),
        M("Which word means the <b>opposite</b> of <b>ancient</b>?", ["modern", "old", "tall", "broken"], 0),
        M("Which word means the <b>same</b> as <b>terrified</b>?", ["very frightened", "a little worried", "calm", "very excited"], 0),
        M("Which word means the <b>opposite</b> of <b>narrow</b>?", ["wide", "thin", "long", "short"], 0),
        M("Which word means the <b>same</b> as <b>furious</b>?", ["very angry", "very happy", "very fast", "very tired"], 0)],
}


def conventions(k):
    """Spelling (12) and grammar (20) items for conventions paper number k (0-4)."""
    spell_a = SPELL_A[k * 6:(k + 1) * 6]
    spell_b = [M("Which word is spelt <b>correctly</b>?", opts, 0) for opts in SPELL_B[k * 3:(k + 1) * 3]]
    spell_c = [B(f"One word in this sentence is spelt wrongly. Write it correctly.<div class=\"jumble\" style=\"font-style:normal\">{s}</div>{{box}}", right,
                 f"“{wrong}” should be “{right}”") for s, wrong, right in SPELL_C[k * 3:(k + 1) * 3]]
    grammar = [items[k] for items in GRAMMAR.values()]
    return spell_a, spell_b, spell_c, grammar
