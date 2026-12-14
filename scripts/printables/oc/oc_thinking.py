"""OC-style Thinking Skills questions (bridge level, Year 3 -> Year 4).

thinking_paper(s) returns 25 questions for set s (1-5): 12 critical-thinking
questions (written by hand, below) mixed with 13 problem-solving questions that
are generated here and solved by brute force, so each has exactly one answer.
Each question: dict(html, options[4], ans, note).
"""
import math
import random
from itertools import permutations

from balance import spread


def CT(text, opts, ans, note="", fixed=False):
    return dict(html=text, options=opts, ans=ans, note=note, fixed=fixed)


WHO = lambda a, b: [f"{a} only", f"{b} only", f"Both {a} and {b}", f"Neither {a} nor {b}"]

CRITICAL = {
    1: [
        CT("Mr Lee said: “If it rains on Friday, the sports carnival will be cancelled.” On Friday, the carnival was cancelled.<br>Jade said: “That means it must have rained on Friday.”<br>Which one of the following shows the mistake Jade has made?",
           ["The carnival might have been cancelled for a different reason.", "Mr Lee did not say what time the carnival would start.", "It might rain again on Saturday.", "Not every student goes to the sports carnival."], 0,
           "rain → cancelled does not mean cancelled → rain"),
        CT("Ms Park said: “Our school should plant trees along the back fence because the playground gets too hot in summer.”<br>Which one of these statements, if true, best supports Ms Park’s argument?",
           ["Trees give shade, which keeps the ground underneath cooler.", "Some students would rather have a new slide.", "Trees take many years to grow tall.", "The back fence was painted last year."], 0),
        CT("Tom said: “I always win at chess when I wear my lucky green socks, so the socks must help me play better.”<br>Which one of these statements, if true, most <b>weakens</b> Tom’s claim?",
           ["Tom only wears the green socks when he plays his little brother, who is just learning chess.", "Green is Tom’s favourite colour.", "Tom has had the socks for two years.", "Tom plays chess every weekend."], 0,
           "his wins are explained by the easy opponent, not the socks"),
        CT("Everyone in the school choir is in Year 3 or Year 4. Nobody in Year 4 plays in the school band. Sasha is in the choir and plays in the band.<br>Which one of these statements <b>must</b> be true?",
           ["Sasha is in Year 3.", "Sasha is in Year 4.", "Everyone in the band is in the choir.", "Nobody in Year 3 plays in the band."], 0),
        CT("To get into the swim team you must swim 50 metres in under 60 seconds <b>and</b> go to at least two training sessions. Leo swam 50 metres in 55 seconds. Mia has been to three training sessions.<br>Leo: “I will definitely get into the swim team.”<br>Mia: “I can’t be sure that I will get into the swim team.”<br>If the information is true, whose reasoning is correct?",
           WHO("Leo", "Mia"), 1, "Leo hasn’t shown he went to training; Mia hasn’t shown her time", fixed=True),
        CT("Ben said: “The library is open until 5 pm, so I will have time to return my book after soccer practice.”<br>Which one of these is an <b>assumption</b> Ben has made?",
           ["Soccer practice will finish in time for Ben to get to the library before 5 pm.", "The library has the book Ben wants to borrow next.", "Soccer practice is on a weekday.", "Ben’s library book is overdue."], 0),
        CT("Lily said: “I read two books by this author and didn’t like them, so I won’t like any of her books.”<br>Which one of the following shows the mistake Lily has made?",
           ["Two books are not enough to know what all of the author’s books are like.", "Lily should read more slowly.", "The author might write another book next year.", "Lily’s friends like the author’s books."], 0),
        CT("A school wants to know whether a new reading program helps students. Class A used the program for a term, and their reading scores went up.<br>Which extra information would best show that the program <b>caused</b> the better scores?",
           ["Class B, which is very like Class A but did not use the program, had scores that stayed the same.", "Class A enjoyed using the program.", "The program cost the school a lot of money.", "Class A had the same teacher all year."], 0),
        CT("At a party, every child had either a sausage or a burger, but not both. There were 12 children and 7 of them had a sausage.<br>Which one of these statements <b>must</b> be true?",
           ["5 children had a burger.", "More children had a burger than a sausage.", "Every child also had a drink.", "7 children had a burger."], 0),
        CT("The council said: “We should build a new car park at the beach, because there are not enough parking spaces on summer weekends.”<br>Which one of these statements, if true, most <b>weakens</b> the council’s argument?",
           ["A new bus service starting next summer will bring most visitors to the beach.", "Lots of people visit the beach in summer.", "The beach is very popular with families.", "The car park would be close to the surf club."], 0),
        CT("You can borrow a school laptop only if you have a library card <b>and</b> you are in Year 3 or above. Aria is in Year 4 but left her library card at home. Ben has a library card and is in Year 2.<br>Aria: “I can’t borrow a laptop today.”<br>Ben: “I can borrow a laptop because I have a library card.”<br>If the information is true, whose reasoning is correct?",
           WHO("Aria", "Ben"), 0, "Aria has no card today; Ben is not in Year 3 or above", fixed=True),
        CT("Kim’s watch shows 3:10. Kim knows that her watch is 10 minutes <b>fast</b>. Her bus comes at 3:15.<br>Which one of these statements is true?",
           ["The bus will come in 15 minutes.", "The bus will come in 5 minutes.", "Kim has missed the bus.", "The bus will come in 25 minutes."], 0, "the real time is 3:00"),
    ],
    2: [
        CT("The coach said: “Players who train every day get picked for the team.” Ravi was picked for the team.<br>Ella said: “So Ravi must train every day.”<br>Which one of the following shows the mistake Ella has made?",
           ["Ravi could have been picked for another reason, such as being a very good player.", "The coach did not say how long training goes for.", "Ravi might not want to be in the team.", "Other players also train every day."], 0),
        CT("Sophie said: “Our school should start a ‘walking bus’ to school, because it would mean fewer cars at the school gate.”<br>Which one of these statements, if true, best supports Sophie’s argument?",
           ["Most families who drive to school live a short walk away.", "Some students ride scooters to school.", "The school gate is painted green.", "Walking buses are popular in other countries."], 0),
        CT("Jess said: “Plants grow faster when they listen to music. I played music to my bean plant and it grew 10 cm in one week.”<br>Which one of these statements, if true, most <b>weakens</b> Jess’s claim?",
           ["Jess’s other bean plant, which heard no music, also grew 10 cm that week.", "Jess played pop music to the plant.", "Beans are easy to grow.", "Jess has a lot of plants."], 0),
        CT("All the red books are on the top shelf. Some of the books on the top shelf are library books. This book is red.<br>Which one of these statements <b>must</b> be true?",
           ["This book is on the top shelf.", "This book is a library book.", "All library books are red.", "Only red books are on the top shelf."], 0),
        CT("At the fair, you win a prize if you get <b>3 balls</b> into a bucket. Each throw costs $1. Mo has $2 and has not thrown yet. Nina has already got 2 balls in and has $1 left.<br>Mo: “I can’t win a prize with the money I have.”<br>Nina: “If my next throw goes in, I will win a prize.”<br>If the information is true, whose reasoning is correct?",
           WHO("Mo", "Nina"), 2, "Mo can only throw twice; Nina needs one more ball and can afford one throw", fixed=True),
        CT("Max said: “It’s sunny now, so we won’t need umbrellas at the zoo this afternoon.”<br>Which one of these is an <b>assumption</b> Max has made?",
           ["The weather will stay sunny all afternoon.", "The zoo lends umbrellas to visitors.", "The zoo is open today.", "Max likes sunny days best."], 0),
        CT("Zoe said: “I saw three magpies swooping people last spring. All magpies must swoop people.”<br>Which one of the following shows the mistake Zoe has made?",
           ["Seeing three magpies does not show what all magpies do.", "Magpies are black and white.", "Zoe should wear a hat in spring.", "Magpies also swoop dogs."], 0),
        CT("A shop owner thinks that putting lollies near the checkout makes people buy more lollies.<br>Which one of these would be the best way to test this idea?",
           ["Put the lollies near the checkout for one month and in the back corner the next month, then compare how many were sold.", "Ask customers whether they like lollies.", "Put the lollies near the checkout and count the sales for one day.", "Make the lollies cheaper for a week."], 0),
        CT("In a class of 24 students, every student has a brother, a sister, or both. 15 students have a brother and 13 students have a sister.<br>How many students have <b>both</b> a brother and a sister?",
           ["4", "2", "9", "11"], 0, "15 + 13 = 28, which is 4 more than 24"),
        CT("Tim said: “The new playground must be safe because it was built by a big company.”<br>Which one of these statements, if true, most <b>weakens</b> Tim’s argument?",
           ["Last year, a playground built by the same company had to be closed because it was unsafe.", "The new playground has a long slide.", "Big companies build lots of things.", "Some parents have not seen the playground yet."], 0),
        CT("Library rule: students may borrow up to 4 books, but <b>no more than 2</b> of them can be non-fiction. Kai wants 3 non-fiction books. Lara wants 2 non-fiction books and 2 fiction books.<br>Kai: “I’m allowed 4 books, so I can take my 3 non-fiction books.”<br>Lara: “I’m allowed to borrow all the books I want.”<br>If the rule is true, whose reasoning is correct?",
           WHO("Kai", "Lara"), 1, "Kai would have 3 non-fiction; Lara has 4 books with only 2 non-fiction", fixed=True),
        CT("When the school bell rings <b>twice</b>, it means a wet-weather lunch. When it rings <b>three times</b>, it means an assembly. Today the bell rang twice at lunchtime.<br>Which one of these statements <b>must</b> be true?",
           ["Today there is a wet-weather lunch.", "There is no assembly today.", "It is raining heavily.", "Students will eat in the playground."], 0),
    ],
    3: [
        CT("A sign says: “Only members can use the pool after 6 pm.” At 4 pm, Ivy sees Mr Grant swimming.<br>Ivy says: “Mr Grant can’t be a member, because members only swim after 6 pm.”<br>Which one of the following shows the mistake Ivy has made?",
           ["The sign does not say that members can only swim after 6 pm.", "Mr Grant might be getting out of the pool.", "The pool might close at 6 pm.", "Ivy might not be a member."], 0),
        CT("Hamish said: “We should have a class pet fish, because looking after it would teach us to be responsible.”<br>Which one of these statements, if true, best supports Hamish’s argument?",
           ["Students would take turns to feed the fish and clean its tank.", "Fish are very colourful.", "Fish cost less than dogs.", "Some other classes already have pets."], 0),
        CT("Rosa said: “The new bakery must have the best bread in town, because there is always a long line outside.”<br>Which one of these statements, if true, most <b>weakens</b> Rosa’s argument?",
           ["The bakery is so small that only two customers fit inside at a time.", "The bakery opened last month.", "The bakery also sells cakes.", "Rosa eats bread every day."], 0),
        CT("Every student who finished the maths challenge got a sticker. Only students who got a sticker went to the class party. Ned went to the class party.<br>Which one of these statements <b>must</b> be true?",
           ["Ned got a sticker.", "Ned finished the maths challenge.", "Everyone who got a sticker went to the party.", "Ned likes maths."], 0, "stickers could have been given for other things too"),
        CT("In a dice game, you score a point if you roll a 6, <b>or</b> if you roll the same number twice in a row. Pia rolled a 3 and then another 3. Quinn rolled a 5 and then a 6.<br>Pia: “I scored a point on my second roll.”<br>Quinn: “I scored a point on my second roll.”<br>If the information is true, whose reasoning is correct?",
           WHO("Pia", "Quinn"), 2, "Pia rolled the same number twice; Quinn rolled a 6", fixed=True),
        CT("Owen said: “I’ve finished my homework, so I can play video games now.”<br>Which one of these is an <b>assumption</b> Owen has made?",
           ["Finishing his homework is the only thing Owen needs to do before playing.", "Owen likes video games.", "Video games are fun.", "Owen’s homework was easy."], 0),
        CT("An advertisement says: “We asked ten dentists, and nine of them use ZapWhite toothpaste. So ZapWhite must be the best toothpaste.”<br>Which one of the following shows the mistake in the advertisement?",
           ["Ten dentists are too few to show what all dentists think.", "People brush their teeth twice a day.", "Some people do not go to the dentist.", "ZapWhite might cost more than other toothpastes."], 0),
        CT("Lucas thinks his paper plane flies further with a paperclip on its nose.<br>Which one of these would be the <b>fairest</b> test?",
           ["Throw the same plane the same way several times with the paperclip and several times without it, then compare.", "Throw the plane once with the paperclip.", "Ask his friends which plane looks best.", "Throw the plane with the paperclip outside on a windy day, and without it inside."], 0),
        CT("At camp, every child chose canoeing, archery or both. 18 children chose canoeing, 11 chose archery and 5 chose both.<br>How many children were at the camp?",
           ["24", "29", "34", "19"], 0, "18 + 11 − 5"),
        CT("Felix said: “Our team lost the game because the referee was unfair.”<br>Which one of these statements, if true, most <b>weakens</b> Felix’s argument?",
           ["The other team scored five more goals than Felix’s team, and all of them were clear goals.", "The referee was new.", "Felix’s team wore blue shirts.", "The game was played on Saturday."], 0),
        CT("Art competition rule: you can enter if you are <b>7 to 10</b> years old, and each person may enter <b>only one</b> artwork. Gus is 11 and has one painting. Hana is 8 and has two drawings.<br>Gus: “I can’t enter the competition.”<br>Hana: “I can enter both of my drawings.”<br>If the rule is true, whose reasoning is correct?",
           WHO("Gus", "Hana"), 0, "Gus is too old; Hana may enter only one drawing", fixed=True),
        CT("The café is open every day except Monday. It also closes on public holidays. Today the café is open.<br>Which one of these statements <b>must</b> be true?",
           ["Today is not Monday.", "Today is a weekend.", "The café will be open tomorrow.", "Yesterday was a public holiday."], 0),
    ],
    4: [
        CT("The teacher said: “Students who read every night improve their spelling.” Chloe’s spelling improved this term.<br>Chloe’s dad said: “Chloe must have been reading every night.”<br>Which one of the following shows the mistake Chloe’s dad has made?",
           ["Chloe’s spelling could have improved for another reason, such as practising her spelling list.", "The teacher did not say which books to read.", "Chloe likes reading comics.", "Other students also read every night."], 0),
        CT("Nora said: “Our street should have a speed bump, because cars drive too fast past the park.”<br>Which one of these statements, if true, best supports Nora’s argument?",
           ["Speed bumps make drivers slow down.", "The park has a new swing.", "Speed bumps are painted yellow.", "The street has lots of trees."], 0),
        CT("Arlo said: “Carrots must be good for your eyes. My grandpa eats carrots every day and he has great eyesight.”<br>Which one of these statements, if true, most <b>weakens</b> Arlo’s argument?",
           ["Grandpa had great eyesight long before he started eating carrots every day.", "Grandpa grows carrots in his garden.", "Carrots are orange.", "Arlo does not like carrots."], 0),
        CT("Nobody who forgets their hat is allowed to play outside. Everyone who plays outside gets a sun-safe sticker. Mira did <b>not</b> get a sticker.<br>Which one of these statements <b>must</b> be true?",
           ["Mira did not play outside.", "Mira forgot her hat.", "Mira stayed at home.", "Everyone who wore a hat got a sticker."], 0, "everyone who plays outside gets a sticker, so no sticker means no playing outside"),
        CT("A movie is for children aged 8 and over, <b>or</b> younger children who come with an adult. Ollie is 7 and is going with his mum. Pam is 9 and is going without an adult.<br>Ollie: “I’m allowed to see the movie.”<br>Pam: “I’m not allowed to see the movie because I don’t have an adult with me.”<br>If the information is true, whose reasoning is correct?",
           WHO("Ollie", "Pam"), 0, "Ollie has an adult; Pam is over 8 so she doesn’t need one", fixed=True),
        CT("Ruby said: “Our class will win the reading challenge again this term, because we read the most books last term.”<br>Which one of these is an <b>assumption</b> Ruby has made?",
           ["Her class will read more books than the other classes again this term.", "Ruby likes reading.", "There are lots of classes in the school.", "The library has plenty of books."], 0),
        CT("Dev said: “This shop sells the cheapest shoes in town. I know because the sign in its window says so.”<br>Which one of the following shows the mistake Dev has made?",
           ["A shop’s own sign is not proof that its shoes are the cheapest.", "Dev does not need new shoes.", "Shoes come in many sizes.", "The shop might close early today."], 0),
        CT("Gina thinks her dog eats more when its food is in the blue bowl than in the red bowl.<br>Which one of these would be the <b>fairest</b> test?",
           ["For two weeks, give the same amount of the same food at the same time each day, swapping bowls each day, and measure what is eaten.", "Use the blue bowl in the morning and the red bowl at night.", "Ask the vet which bowl is better.", "Put meat in the blue bowl and dry biscuits in the red bowl."], 0),
        CT("At a fruit stall, every bag has apples, oranges or both. 20 bags have apples, 14 bags have oranges and 8 bags have both.<br>How many bags are there altogether?",
           ["26", "34", "42", "18"], 0, "20 + 14 − 8"),
        CT("The mayor said: “The new bike path is a failure, because only 20 people used it on its first day.”<br>Which one of these statements, if true, most <b>weakens</b> the mayor’s argument?",
           ["It rained heavily all day on the bike path’s first day.", "The bike path is 5 km long.", "Some bikes are expensive.", "The mayor rides a bike to work."], 0),
        CT("To join the coding club you must be in <b>Year 3 or Year 4</b> and have a parent’s permission. Sia is in Year 5 and has permission. Rex is in Year 4 and his mum has said yes.<br>Sia: “I can join the coding club because I have permission.”<br>Rex: “I can join the coding club.”<br>If the information is true, whose reasoning is correct?",
           WHO("Sia", "Rex"), 1, "Sia is in Year 5; Rex meets both rules", fixed=True),
        CT("Ella is older than Finn. Finn is older than Gia. Hugo is younger than Gia.<br>Which one of these statements <b>must</b> be true?",
           ["Ella is older than Hugo.", "Finn is the oldest.", "Gia is the youngest.", "Hugo is older than Finn."], 0, "Ella > Finn > Gia > Hugo"),
    ],
    5: [
        CT("A sign at the fair says: “Everyone who buys a ride ticket gets a free drink.” Leo has a free drink.<br>Kim said: “So Leo must have bought a ride ticket.”<br>Which one of the following shows the mistake Kim has made?",
           ["Leo might have got a free drink in another way, such as from a friend.", "The sign does not say which rides are best.", "Leo might not like the drink.", "Kim did not buy a ticket."], 0),
        CT("Ivy said: “We should switch off the classroom lights at lunchtime, because it would save electricity.”<br>Which one of these statements, if true, best supports Ivy’s argument?",
           ["The classroom is empty at lunchtime but the lights stay on the whole time.", "Electricity comes from power stations.", "The lights are on the ceiling.", "Some classrooms have big windows."], 0),
        CT("Jay said: “Some dinosaurs died out because they were too slow to catch food.”<br>Which one of these statements, if true, most <b>weakens</b> Jay’s argument?",
           ["The fastest dinosaurs died out at the same time as the slowest ones.", "Some dinosaurs ate plants.", "Dinosaurs lived a very long time ago.", "Jay has read many books about dinosaurs."], 0),
        CT("In Mr Ray’s class, everyone who plays the piano also plays the guitar. Nobody who plays the guitar plays the drums. Kat plays the piano.<br>Which one of these statements <b>must</b> be true?",
           ["Kat plays the guitar but not the drums.", "Kat plays the drums.", "Everyone who plays the guitar plays the piano.", "Kat plays only the piano."], 0),
        CT("At the shop you get a free ice cream if you buy <b>two drinks</b>, <b>or</b> if you show a birthday badge. Lou bought one drink and is wearing a birthday badge. Max bought two drinks but has no badge.<br>Lou: “I will get a free ice cream.”<br>Max: “I will get a free ice cream too.”<br>If the information is true, whose reasoning is correct?",
           WHO("Lou", "Max"), 2, "Lou has a badge; Max bought two drinks — either one is enough", fixed=True),
        CT("Kip said: “I get $10 pocket money every week and the game I want costs $40, so I will be able to buy it in 4 weeks.”<br>Which one of these is an <b>assumption</b> Kip has made?",
           ["Kip will not spend any of his pocket money in the next 4 weeks.", "The game is fun to play.", "Kip gets $10 every week.", "Kip’s friends have the game."], 0, "the $10 a week is stated, not assumed"),
        CT("Wren said: “Everyone in my family loves spicy food, so everyone in Australia must love spicy food.”<br>Which one of the following shows the mistake Wren has made?",
           ["One family is not enough to know what everyone in Australia likes.", "Spicy food can be very hot.", "Wren’s family eats dinner together.", "Some spicy food comes from other countries."], 0),
        CT("Scientists want to know whether a new food helps hens lay more eggs.<br>Which one of these plans is the best?",
           ["Give half the hens the new food and half the usual food, keep everything else the same, and count the eggs from each group.", "Give all the hens the new food and count the eggs for one day.", "Give the new food only to the youngest hens.", "Ask farmers what they think of the new food."], 0),
        CT("28 children were asked about their pets. 12 have a cat, 10 have a dog and 3 have both a cat and a dog.<br>How many children have <b>neither</b> a cat nor a dog?",
           ["9", "6", "3", "19"], 0, "12 + 10 − 3 = 19 have a pet; 28 − 19"),
        CT("Ben said: “The library must be closed today, because its lights are off.”<br>Which one of these statements, if true, most <b>weakens</b> Ben’s argument?",
           ["There is a blackout on Ben’s street, so every building on it has its lights off.", "The library is next to the park.", "The library has thousands of books.", "Ben wants to borrow a book about sharks."], 0),
        CT("Spelling test rule: a score of <b>8 or more</b> out of 10 earns a gold star. A score of <b>10</b> out of 10 also earns a certificate. Ana scored 10. Bo scored 7.<br>Ana: “I will get a certificate but not a gold star.”<br>Bo: “I will get a gold star.”<br>If the rule is true, whose reasoning is correct?",
           WHO("Ana", "Bo"), 3, "Ana gets both; Bo’s 7 is below 8", fixed=True),
        CT("Every Tuesday and Thursday, Lily’s class has PE. On days when the class has PE, students wear sports uniform. Today is Thursday.<br>Which one of these statements <b>must</b> be true?",
           ["Lily’s class should wear sports uniform today.", "Lily will win a race today.", "Lily’s class has PE tomorrow.", "Lily’s class has PE every day."], 0, "the rule doesn’t say PE is only on those days"),
    ],
}


# ---------------------------------------------------------------- generated problem solving
def four(correct, cands, rng, sort=True):
    if sort and isinstance(correct, int):
        out = spread(correct, cands, rng, 4)
        return [str(x) for x in out], out.index(correct)
    out = [correct]
    for c in cands:
        if c is not None and c not in out:
            out.append(c)
        if len(out) == 4:
            break
    k = 1
    while len(out) < 4 and isinstance(correct, int):
        for c in (correct + k, correct - k):
            if c > 0 and c not in out and len(out) < 4:
                out.append(c)
        k += 1
    assert len(out) == 4, (correct, cands)
    if sort and all(isinstance(x, int) for x in out):
        out.sort()
    else:
        rng.shuffle(out)
    return [str(x) for x in out], out.index(correct)


def order_puzzle(rng, names, kind):
    """Generate clues (race finishing order) until exactly one order fits."""
    n = len(names)
    truth = list(names)
    rng.shuffle(truth)
    pos = {p: k for k, p in enumerate(truth)}
    clues = []

    def fits(order):
        ps = {p: k for k, p in enumerate(order)}
        return all(c[1](ps) for c in clues)

    pool = []
    for a in names:
        for b in names:
            if a != b and pos[a] < pos[b]:
                if pos[b] == pos[a] + 1:
                    pool.append((f"{b} finished straight after {a}.", lambda ps, a=a, b=b: ps[b] == ps[a] + 1))
                pool.append((f"{a} finished before {b}.", lambda ps, a=a, b=b: ps[a] < ps[b]))
    for a in names:
        if pos[a] not in (0, n - 1):
            pool.append((f"{a} did not finish first or last.", lambda ps, a=a: ps[a] not in (0, n - 1)))
    rng.shuffle(pool)
    for c in pool:
        sols = [o for o in permutations(names) if fits(o)]
        if len(sols) == 1:
            break
        clues.append(c)
        new = [o for o in permutations(names) if fits(o)]
        if len(new) == len(sols):
            clues.pop()
    sols = [o for o in permutations(names) if fits(o)]
    assert len(sols) == 1 and list(sols[0]) == truth
    return clues, truth


def seat_puzzle(rng, names):
    n = len(names)
    truth = list(names)
    rng.shuffle(truth)
    pos = {p: k for k, p in enumerate(truth)}
    pool = []
    for a in names:
        if pos[a] in (0, n - 1):
            pool.append((f"{a} sits at one end of the row.", lambda ps, a=a: ps[a] in (0, n - 1)))
        else:
            pool.append((f"{a} does not sit at either end.", lambda ps, a=a: ps[a] not in (0, n - 1)))
        for b in names:
            if a < b:
                if abs(pos[a] - pos[b]) == 1:
                    pool.append((f"{a} sits next to {b}.", lambda ps, a=a, b=b: abs(ps[a] - ps[b]) == 1))
                else:
                    pool.append((f"{a} does not sit next to {b}.", lambda ps, a=a, b=b: abs(ps[a] - ps[b]) != 1))
            if a != b and pos[a] < pos[b]:
                pool.append((f"{a} sits somewhere to the left of {b}.", lambda ps, a=a, b=b: ps[a] < ps[b]))
    rng.shuffle(pool)
    clues = []

    def count():
        return sum(1 for o in permutations(names) if all(c[1]({p: k for k, p in enumerate(o)}) for c in clues))

    for c in pool:
        if count() == 1:
            break
        before = count()
        clues.append(c)
        if count() == before:
            clues.pop()
    sols = [o for o in permutations(names) if all(c[1]({p: k for k, p in enumerate(o)}) for c in clues)]
    assert len(sols) == 1
    return clues, list(sols[0])


def shift_word(w, k):
    return "".join(chr((ord(ch) - 65 + k) % 26 + 65) for ch in w)


def grid_svg(m, n, labels=False):
    c = 34
    W, H = n * c + 8 + (24 if labels else 0), m * c + 8 + (24 if labels else 0)
    ox, oy = (16 if labels else 4), (4)
    s = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    for r in range(m + 1):
        s.append(f'<line x1="{ox}" y1="{oy + r * c}" x2="{ox + n * c}" y2="{oy + r * c}" stroke="#111" stroke-width="2"/>')
    for q in range(n + 1):
        s.append(f'<line x1="{ox + q * c}" y1="{oy}" x2="{ox + q * c}" y2="{oy + m * c}" stroke="#111" stroke-width="2"/>')
    if labels:
        s.append(f'<circle cx="{ox}" cy="{oy + m * c}" r="5" fill="#111"/><text x="{ox - 12}" y="{oy + m * c + 18}" font-size="14" font-weight="700" font-family="Helvetica, Arial">A</text>')
        s.append(f'<circle cx="{ox + n * c}" cy="{oy}" r="5" fill="#111"/><text x="{ox + n * c + 6}" y="{oy + 4}" font-size="14" font-weight="700" font-family="Helvetica, Arial">B</text>')
    s.append("</svg>")
    return "".join(s)


def solving(s):
    rng = random.Random(9300 + s)
    i = s - 1
    P = []

    def add(html, correct, cands, note="", sort=True):
        opts, ans = four(correct, cands, rng, sort)
        P.append(dict(html=html, options=opts, ans=ans, note=note))

    # P1 race order
    names = [["Amy", "Ben", "Cal", "Dee", "Eli"], ["Fay", "Gus", "Hal", "Ira", "Jo"], ["Kat", "Lou", "Mo", "Ned", "Ola"],
             ["Pip", "Quin", "Rae", "Sid", "Tess"], ["Uma", "Vic", "Will", "Xia", "Yan"]][i]
    clues, truth = order_puzzle(rng, names, "race")
    add("Five children ran a race. There were no ties.<br>" + "<br>".join("&bull; " + c[0] for c in clues) + "<br>Who came <b>third</b>?",
        truth[2], [x for x in names if x != truth[2]], "order: " + ", ".join(truth), sort=False)

    # P2 seating
    sn = [["Ava", "Bo", "Cy", "Di"], ["Eve", "Finn", "Gem", "Hux"], ["Ivy", "Jed", "Kit", "Liv"], ["Max", "Nia", "Oz", "Pia"], ["Rex", "Sky", "Tam", "Viv"]][i]
    clues, order = seat_puzzle(rng, sn)
    seat = [1, 2, 1, 2, 1][i]
    add("Four friends sit in a row of four chairs, numbered 1 to 4 from left to right.<br>" + "<br>".join("&bull; " + c[0] for c in clues) + f"<br>Who sits in chair <b>{seat + 1}</b>?",
        order[seat], [x for x in sn if x != order[seat]], "left to right: " + ", ".join(order), sort=False)

    # P3 letter-shift code
    k, w1, w2 = [(1, "CAT", "DOG"), (2, "BUS", "CAR"), (-1, "SUN", "HAT"), (3, "PIG", "COW"), (2, "MAP", "BOX")][i]
    right = shift_word(w2, k)
    add(f"In a secret code, <b>{w1}</b> is written as <b>{shift_word(w1, k)}</b>. How is <b>{w2}</b> written in the same code?",
        right, [shift_word(w2, -k), shift_word(w2, k + 1), shift_word(w2[:2], k) + w2[2], w2[::-1]], f"each letter moves {abs(k)} {'forward' if k > 0 else 'back'} in the alphabet", sort=False)

    # P4 letter values
    val = lambda w: sum(ord(ch) - 64 for ch in w)
    target, words = [(16, ["FACE", "BEAD", "CAGE", "DEED"]), (18, ["BAKE", "CAFE", "HEAD", "FADE"]), (27, ["HIDE", "BIKE", "JADE", "GLAD"]),
                     (21, ["CAGE", "BEAD", "DICE", "FACE"]), (28, ["DOG", "HEN", "LAMB", "GAME"])][i]
    hits = [w for w in words if val(w) == target]
    assert len(hits) == 1, (s, [(w, val(w)) for w in words])
    add(f"In a word game, A = 1, B = 2, C = 3 and so on up to Z = 26. The value of a word is the total of its letters, so <b>BAD</b> = 2 + 1 + 4 = 7.<br>Which word has a value of <b>{target}</b>?",
        hits[0], [w for w in words if w != hits[0]], ", ".join(f"{w} = {val(w)}" for w in words), sort=False)

    # P5 dice: the four side faces always total 14
    top = [3, 5, 2, 6, 1][i]
    add(f"On a dice, the numbers on opposite faces always add up to 7. A dice is placed on a table with <b>{top}</b> on top. What is the total of the numbers on the <b>four side faces</b> (not the top or the bottom)?",
        14, [21 - top, 21, 7 + top], "top + bottom = 7, so the sides are 21 − 7 = 14 (whatever is on top)")

    # P6 squares in a grid
    m, n = [(2, 3), (3, 3), (2, 4), (3, 4), (2, 5)][i]
    sq = sum((m - k + 1) * (n - k + 1) for k in range(1, min(m, n) + 1))
    alt6 = f"[Figure: a grid of small squares, {m} rows by {n} columns]"
    add(f"How many squares of <b>any size</b> are there in this grid?<div class=\"fig\">{grid_svg(m, n)}</div>",
        sq, [m * n, m * n + 1, sq + 2], " + ".join(f"{(m - k + 1) * (n - k + 1)} of size {k}×{k}" for k in range(1, min(m, n) + 1)))
    P[-1]["alt"] = alt6

    # P7 repeating visits (brute force)
    a, b, month = [(3, 4, "June"), (2, 5, "May"), (4, 6, "March"), (3, 5, "August"), (4, 5, "July")][i]
    day = next(d for d in range(2, 40) if (d - 1) % a == 0 and (d - 1) % b == 0)
    add(f"Ana goes to the library every <b>{a}</b> days. Ben goes every <b>{b}</b> days. They both went on <b>1 {month}</b>. On what date will they next both go to the library on the same day?",
        f"{day} {month}", [f"{1 + a * b + a} {month}" if a * b + a < 30 else f"{day + 2} {month}", f"{1 + a + b} {month}", f"{a * b} {month}", f"{day - 1} {month}"],
        f"every {math.lcm(a, b)} days after 1 {month}", sort=False)

    # P8 balance substitution
    ka, kb, kc, ask = [(2, 3, 2, 4), (3, 2, 3, 6), (2, 5, 2, 4), (4, 2, 3, 2), (3, 4, 2, 6)][i]
    # ka apples = kb oranges ; 1 orange = kc plums ; how many plums = ask apples
    assert (ask * kb) % ka == 0
    ans_p = ask * kb // ka * kc
    add(f"On a balance scale, <b>{ka} apples</b> weigh the same as <b>{kb} oranges</b>, and <b>1 orange</b> weighs the same as <b>{kc} plums</b>. How many plums weigh the same as <b>{ask} apples</b>?",
        ans_p, [ask * kc, ask * kb, ans_p + kc], f"{ask} apples = {ask * kb // ka} oranges = {ans_p} plums")

    # P9 order of weights from a chain of comparisons (brute force)
    things = [["the cat", "the dog", "the rabbit", "the goat"], ["box A", "box B", "box C", "box D"], ["the red bag", "the blue bag", "the green bag", "the pink bag"],
              ["the melon", "the pumpkin", "the pineapple", "the cabbage"], ["parcel 1", "parcel 2", "parcel 3", "parcel 4"]][i]
    chain = list(things)
    rng.shuffle(chain)  # heaviest first
    clues9 = [(chain[k], chain[k + 1]) for k in range(3)]
    rng.shuffle(clues9)
    orders = [o for o in permutations(things) if all(o.index(x) < o.index(y) for x, y in clues9)]
    assert len(orders) == 1
    ask_light = i % 2 == 1
    target9 = chain[2] if ask_light else chain[1]
    cap = lambda t_: t_[0].upper() + t_[1:]
    add("Four things were weighed.<br>" + "<br>".join(f"&bull; {cap(x)} is heavier than {y}." for x, y in clues9)
        + f"<br>Which one is the <b>{'second lightest' if ask_light else 'second heaviest'}</b>?",
        cap(target9), [cap(x) for x in things if x != target9], "heaviest to lightest: " + ", ".join(chain), sort=False)

    # P10 one person telling the truth (brute force)
    ppl = [["Ari", "Bea", "Col"], ["Dan", "Eva", "Fox"], ["Gil", "Hope", "Ian"], ["Jaz", "Kev", "Lia"], ["Mel", "Nat", "Oli"]][i]
    while True:
        stmts = []
        for speaker in ppl:
            other = rng.choice([p for p in ppl if p != speaker])
            kind = rng.choice(["did", "didnt", "me_not"])
            if kind == "did":
                stmts.append((speaker, f"“{other} did it.”", lambda c, o=other: c == o))
            elif kind == "didnt":
                stmts.append((speaker, f"“{other} didn’t do it.”", lambda c, o=other: c != o))
            else:
                stmts.append((speaker, "“I didn’t do it.”", lambda c, sp=speaker: c != sp))
        sols = [c for c in ppl if sum(f(c) for _, _, f in stmts) == 1]
        if len(sols) == 1:
            break
    add(f"One of {ppl[0]}, {ppl[1]} and {ppl[2]} broke a vase.<br>" + "<br>".join(f"&bull; {sp} says: {t}" for sp, t, _ in stmts) + "<br>Only <b>one</b> of them is telling the truth. Who broke the vase?",
        sols[0], [p for p in ppl if p != sols[0]] + ["You can’t tell"], "try each person and count the true statements", sort=False)

    # P11 clock that gains time
    gain, hrs, start = [(2, 6, 9), (3, 4, 8), (5, 3, 10), (2, 5, 7), (4, 4, 11)][i]
    end_h = start + hrs
    shown = f"{(end_h - 1) % 12 + 1}:{gain * hrs:02d} {'am' if end_h < 12 else 'pm'}"
    plain = f"{(end_h - 1) % 12 + 1}:00 {'am' if end_h < 12 else 'pm'}"
    add(f"A clock gains <b>{gain} minutes</b> every hour. It was set to the correct time at <b>{start}:00 am</b>. What time will it show when the real time is <b>{plain}</b> the same day?",
        shown, [plain, f"{(end_h - 1) % 12 + 1}:{gain:02d} {'am' if end_h < 12 else 'pm'}", f"{(end_h - 2) % 12 + 1}:{60 - gain * hrs:02d} {'am' if end_h - 1 < 12 else 'pm'}"],
        f"{hrs} hours × {gain} minutes = {gain * hrs} minutes fast", sort=False)

    # P12 repeating pattern
    pats = [("■ ▲ ● ", 3, 23), ("★ ★ ◆ ● ", 4, 30), ("▲ ● ● ■ ■ ", 5, 27), ("◆ ■ ", 2, 19), ("● ▲ ★ ■ ", 4, 42)][i]
    seq = pats[0].split()
    nth = pats[2]
    item = seq[(nth - 1) % len(seq)]
    names_ = {"■": "square ■", "▲": "triangle ▲", "●": "circle ●", "★": "star ★", "◆": "diamond ◆"}
    shown_seq = " ".join((seq * 3)[:len(seq) * 2 + 1])
    add(f"A pattern repeats like this:<div class=\"big\">{shown_seq} …</div>What is the <b>{nth}{'st' if nth % 10 == 1 and nth != 11 else 'nd' if nth % 10 == 2 and nth != 12 else 'rd' if nth % 10 == 3 and nth != 13 else 'th'}</b> shape in the pattern?",
        names_[item], [names_[k_] for k_ in dict.fromkeys(seq) if k_ != item] + [v for k_, v in names_.items() if k_ != item], f"the pattern repeats every {len(seq)}; {nth} = {len(seq)} × {(nth - 1) // len(seq)} + {(nth - 1) % len(seq) + 1}", sort=False)

    # P13 shortest routes on a grid (brute force)
    m, n = [(2, 2), (2, 3), (1, 4), (3, 3), (2, 4)][i]
    routes = math.comb(m + n, m)
    add(f"You can only walk along the lines of this grid, moving <b>right</b> or <b>up</b>. How many different routes are there from A to B?<div class=\"fig\">{grid_svg(m, n, labels=True)}</div>",
        routes, [m * n, m + n, routes + 2], "count the ways to reach each corner and add as you go")
    P[-1]["alt"] = f"[Figure: a grid {m} square{'s' if m > 1 else ''} high and {n} squares wide; A is the bottom-left corner, B is the top-right corner]"

    assert len(P) == 13
    return P


def thinking_paper(s):
    rng = random.Random(9900 + s)
    crit = []
    for q in CRITICAL[s]:
        q = dict(q)
        if not q.pop("fixed"):
            opts = list(q["options"])
            right = opts[q["ans"]]
            rng.shuffle(opts)
            q["options"], q["ans"] = opts, opts.index(right)
        crit.append(q)
    solve = solving(s)
    out = []
    for k in range(13):  # interleave: problem, critical, problem, critical ...
        out.append(solve[k])
        if k < 12:
            out.append(crit[k])
    assert len(out) == 25
    return out


if __name__ == "__main__":
    import re
    for s in range(1, 6):
        qs = thinking_paper(s)
        print("set", s, "answer spread", [sum(1 for q in qs if q["ans"] == k) for k in range(4)])
        for k, q in enumerate(qs, 1):
            if "&bull;" in q["html"] or "code" in q["html"] or "clock" in q["html"] or "pattern" in q["html"]:
                print(f"  {k}. {re.sub('<[^>]+>', ' ', q['html'])[:300]} | {q['options']} -> {'ABCD'[q['ans']]} | {q['note']}")
