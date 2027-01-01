# Lesson LP: Verbs of motion with prefixes.
# Unnumbered lesson placed after LN, before the L10 placeholder.
# L10–L12 stay reserved and are not renumbered.
# Built from Christopher's tutor notes: пойти/поехать, the 11 prefixes + prepositions/cases,
# spelling & stress (ъ, -о-, -йти, вы́-), aspect pairs (прийти/приходить, приехать/приезжать),
# preposition pairs (к–от, в–из, на–с), past tense шёл/шла/шло/шли, and Brest/shop/Vegas/Minsk dialogues.

def build(t, ru, exl):
    def rv(inner, hint="Say each word out loud first. Then check the stress:"):
        return ('<div class="rv nostress"><div class="rvbar"><span class="rvh">%s</span>'
                '<button type="button" class="sbtn" data-rv="1" aria-pressed="false">Show stress ´</button></div>%s</div>') % (hint, inner)

    S = []

    # Step 1
    S.append({"h": "Step 1 · Setting off and the future: пойти / поехать", "open": True, "html":
      "<p>Before the 11 directional prefixes, start with " + ru("по-") + ": " + ru("пойти́") + " (on foot) and " + ru("пое́хать") + " (by vehicle). Adding " + ru("по-") + " to " + ru("идти / ехать") + " turns the verb <b>perfective</b> and means <b>to set off, start going</b>, or <b>to go (a one-time future trip)</b>.</p>"
      + t(["Verb", "Role", "Example"], [
        [ru("пойти / поехать") + " (pf.)", "<b>set off</b> (past), <b>will go</b> (one-time future), or infinitive after " + ru("хочу / могу"), ru("Я поеду в горы.") + " · " + ru("Она пошла в магазин.")],
        [ru("идти / ехать") + " (impf.)", "<b>on the way right now</b> (one-way trip in progress)", ru("Я еду в Брест с другом.") + " · " + ru("Я еду в кофейню.")],
        [ru("ходить / ездить") + " (impf.)", "<b>habit / repeated trips</b>, or a <b>completed round trip</b> in the past (went and came back)", ru("Куда вы ездили вчера? — Я ездил в магазин.") + " · " + ru("Обычно я езжу на машине.")],
      ])
      + "<p><b>Compare the two past tenses:</b></p>"
      + exl([("— Марина дома? — Нет, она пошла в магазин.", "She set off for the store and is still there / on the way (пошла)."),
             ("— Его нет дома, он поехал в спортзал.", "He headed off to the gym and isn’t back yet (поехал)."),
             ("— Куда вы ездили вчера? — Я ездил в магазин.", "Round trip yesterday: went there and came back (ездил)."),
             ("Обычно я езжу на машине, но сегодня я поеду на автобусе.", "Habit = езжу; today’s one-time trip = поеду.")])
      + "<p><b>Weather starting</b> also uses " + ru("пойти") + " (masculine " + ru("пошёл") + " for " + ru("дождь") + " and " + ru("снег") + ", both masculine nouns):</p>"
      + exl([("Час назад в Минске пошёл дождь.", "An hour ago it started raining in Minsk."),
             ("Я думаю, через пять минут пойдёт дождь.", "I think it will start raining in 5 minutes."),
             ("Пять минут назад пошёл снег.", "It started snowing 5 minutes ago."),
             ("Вчера мы хотели пойти в парк, но пошёл дождь, и мы смотрели телевизор весь вечер.", "Yesterday we wanted to go to the park, but it started raining…")])
      + "<p><b>With " + ru("хотеть / мочь") + " and future plans:</b></p>"
      + exl([("Ты не хочешь сегодня пойти в Ростикс?", "Don’t you want to go to Rostics today?"),
             ("Хочешь пойти с нами? — Извини, я не пойду с вами.", "Want to come with us? — Sorry, I won’t go with you."),
             ("Я пойду на премьеру фильма с девушкой.", "I’ll go to the movie premiere with my girlfriend."),
             ("Утром мы поехали в парк, а потом поехали в кино.", "In the morning we went to the park, and then to the movies (a chain of actions uses по-).")])
      + "<p><b>Natural Russian notes from your lesson:</b> Russians usually say " + ru("Я еду с другом") + " or " + ru("со своим другом") + " rather than " + ru("с моим другом") + " — when the friend is your own, " + ru("свой") + " is preferred and often dropped. And " + ru("Я могу поехать с вами?") + " uses " + ru("вами") + " when speaking to two people (you and your friend); for one friend you call " + ru("ты") + ", say " + ru("с тобой") + ".</p>"})

    # Step 2
    S.append({"h": "Step 2 · The 11 motion prefixes (and German separable prefixes)", "open": False, "html":
      "<p>If you learned German, you already know how this system works. German attaches a directional prefix to <i>gehen</i> or <i>fahren</i> (<i>ankommen, weggehen, hineingehen, hinausgehen, vorbeigehen, umfahren</i>). Russian attaches one of <b>11 directional prefixes</b> to " + ru("-йти") + " (on foot) or " + ru("-ехать") + " (by vehicle). Unlike German, the Russian prefix never separates — and it makes the verb <b>perfective</b>.</p>"
      + t(["Prefix", "Meaning (German hook)", "On foot / By vehicle"], [
        [ru("при-"), "arrive, come (<i>ankommen</i>)", ru("прийти / приехать")],
        [ru("у-"), "leave, go away (<i>weggehen</i>)", ru("уйти / уехать")],
        [ru("в- / во-"), "enter, go in (<i>hineingehen</i>)", ru("войти / въехать")],
        [ru("вы-"), "exit, step out (<i>hinausgehen</i>)", ru("выйти / выехать")],
        [ru("за-"), "stop by on the way (<i>vorbeischauen</i>)", ru("зайти / заехать")],
        [ru("до-"), "reach, get as far as (<i>erreichen</i>)", ru("дойти / доехать")],
        [ru("пере-"), "cross; move home (<i>überqueren / umziehen</i>)", ru("перейти / переехать")],
        [ru("под- / подо-"), "approach, come up to (<i>herangehen</i>)", ru("подойти / подъехать")],
        [ru("от- / ото-"), "move away from (<i>weggehen von</i>)", ru("отойти / отъехать")],
        [ru("про-"), "go past / through / along (<i>vorbeigehen</i>)", ru("пройти / проехать")],
        [ru("об- / обо-"), "go around, bypass (<i>umgehen / umfahren</i>)", ru("обойти / объехать")],
      ])
      + "<p>Notice the four natural <b>opposite pairs</b>: " + ru("при- ↔ у-") + " (arrive ↔ leave), " + ru("в- ↔ вы-") + " (in ↔ out), " + ru("под- ↔ от-") + " (approach ↔ step away), and " + ru("пере- / про- / об-") + " (across / through or past / around).</p>"})

    # Step 3
    S.append({"h": "Step 3 · Prefix + preposition + case", "open": False, "html":
      "<p>Each prefix expects a specific <b>preposition</b> and <b>grammatical case</b>. Learn the prefix and its preposition together as one unit — just as in German you learn <i>in + Akkusativ</i> vs. <i>aus + Dativ</i>.</p>"
      + t(["Prefix", "Preposition + Case", "Examples from your notes"], [
        [ru("при-"), ru("в, на") + " + <b>accusative</b> (places)<br>" + ru("к") + " + <b>dative</b> (people)", ru("прийти в банк, приехать на работу, прийти к нам")],
        [ru("у-"), ru("из, с") + " + <b>genitive</b> (places)<br>" + ru("от") + " + <b>genitive</b> (people)", ru("уйти из банка, уехать с работы")],
        [ru("в-"), ru("в, на") + " + <b>accusative</b>", ru("войти в комнату, въехать на площадь")],
        [ru("вы-"), ru("из, с") + " + <b>genitive</b>", ru("выйти из дома, выехать с площади")],
        [ru("за-"), ru("в, на") + " + <b>accusative</b> (places)<br>" + ru("к") + " + <b>dative</b> (people)", ru("зайти на работу, заехать в банк, зайти к другу")],
        [ru("до-"), ru("до") + " + <b>genitive</b>", ru("дойти до парка, доехать до улицы, Как дойти до резиденции Лукашенко?")],
        [ru("пере-"), "<b>direct object (accusative)</b> — or " + ru("через") + " + acc.<br>change residence: " + ru("в, на") + " + <b>accusative</b>", ru("перейти улицу, переехать в Москву")],
        [ru("под-"), ru("к") + " + <b>dative</b>", ru("подойти к банку, подъехать к отелю, Подойди, пожалуйста.")],
        [ru("от-"), ru("от") + " + <b>genitive</b>", ru("отойти от банка, отъехать от отеля")],
        [ru("про-"), ru("мимо") + " + <b>genitive</b> (past)<br>" + ru("по") + " + <b>dative</b> (along)<br>" + ru("через") + " + <b>accusative</b> (through)", ru("пройти мимо дома, проехать мимо банка; пройти по улице, проехать по мосту; пройти через парк, проехать через город")],
        [ru("об-"), "<b>direct object (accusative)</b>", ru("обойти парк, объехать Москву")],
      ])
      + "<p><b>Three quick rules to remember:</b></p>"
      + "<ul class='exl'>"
      + "<li><b>Echo prefixes:</b> " + ru("до-") + " always takes " + ru("до") + " + genitive; " + ru("от-") + " takes " + ru("от") + " + genitive; " + ru("в-") + " takes " + ru("в / на") + " + accusative.</li>"
      + "<li><b>Direct object (no preposition):</b> " + ru("перейти улицу") + " (cross the street) and " + ru("обойти парк / объехать Москву") + " (go around the park / bypass Moscow) take a plain accusative direct object.</li>"
      + "<li><b>" + ru("про-") + " has three jobs:</b> " + ru("мимо") + " + genitive (go past), " + ru("по") + " + dative (go along), and " + ru("через") + " + accusative (go through).</li>"
      + "</ul>"})

    # Step 4
    S.append({"h": "Step 4 · Spelling and stress traps (ъ, -о-, -йти, вы́-)", "open": False, "html":
      "<p>Four small spelling and stress rules prevent almost every mistake with prefixed motion verbs:</p>"
      + "<p><b>1. The hard sign " + ru("ъ") + " before " + ru("-ехать") + ".</b> Whenever a prefix ends in a <b>consonant</b> (" + ru("в-, под-, от-, об-") + "), Russian puts a hard sign " + ru("ъ") + " before the " + ru("е") + " of " + ru("-ехать") + " so the consonant stays hard and " + ru("е") + " keeps its <i>ye</i> sound:</p>"
      + t(["Prefix", "With -ехать (takes ъ)", "With -йти (inserts -о-, NO ъ)"], [
        [ru("в-"), ru("въе́хать") + " (drive in)", ru("войти́") + " (walk in)"],
        [ru("под-"), ru("подъе́хать") + " (drive up to)", ru("подойти́") + " (walk up to)"],
        [ru("от-"), ru("отъе́хать") + " (drive away from)", ru("отойти́") + " (step away from)"],
        [ru("об-"), ru("объе́хать") + " (drive around)", ru("обойти́") + " (walk around)"],
      ])
      + "<p><b>2. No hard sign with " + ru("-йти") + " — instead, insert " + ru("-о-") + ".</b> Those exact same four consonant prefixes add a buffer vowel " + ru("-о-") + " before " + ru("-йти") + ": " + ru("войти, подойти, отойти, обойти") + " (and in the past: " + ru("вошёл, подошёл, отошёл, обошёл") + ").</p>"
      + "<p><b>3. " + ru("-йти") + " spelling:</b> " + ru("идти") + " loses its " + ru("д") + " after every prefix: " + ru("прийти") + " (never <s>притти</s>), " + ru("уйти, зайти, дойти, перейти, выйти") + ". In the future tense, " + ru("прийти") + " drops the " + ru("й") + " too: " + ru("приду, придёшь, придёт, придём, придёте, придут") + ".</p>"
      + "<p><b>4. Stress on " + ru("вы́-") + ":</b> In every perfective verb with " + ru("вы-") + ", the stress is <b>permanently locked on " + ru("вы́-") + "</b> — infinitive, future, past, and imperative. (In the imperfective partner " + ru("выходи́ть / выезжа́ть") + ", the stress moves off " + ru("вы-") + ".)</p>"
      + rv(t(["Infinitive", "Future (я / ты / они)", "Past (он / она / они)"], [
        [ru("вы́йти"), ru("вы́йду, вы́йдешь, вы́йдут"), ru("вы́шел, вы́шла, вы́шли")],
        [ru("вы́ехать"), ru("вы́еду, вы́едешь, вы́едут"), ru("вы́ехал, вы́ехала, вы́ехали")],
        [ru("прийти́"), ru("приду́, придёшь, приду́т"), ru("пришёл, пришла́, пришли́")],
        [ru("въе́хать"), ru("въе́ду, въе́дешь, въе́дут"), ru("въе́хал, въе́хала, въе́хали")],
      ]))})

    # Step 5
    S.append({"h": "Step 5 · One-time result vs. habitual: прийти / приходить, приехать / приезжать", "open": False, "html":
      "<p>We will cover Russian verbal aspect in full in Lesson 11, but you already need one practical distinction right now: every directional prefix creates a <b>pair</b> of verbs.</p>"
      + t(["Perfective (one-time trip / result / future)", "Imperfective (habitual / repeated / right now)"], [
        [ru("прийти́") + " — arrive once (on foot)", ru("приходи́ть") + " — arrive regularly (on foot)"],
        [ru("прие́хать") + " — arrive once (by vehicle)", ru("приезжа́ть") + " — arrive regularly (by vehicle)"],
        [ru("зайти́") + " — drop in once", ru("заходи́ть") + " — drop in regularly"],
        [ru("уйти́ / уе́хать") + " — leave once", ru("уходи́ть / уезжа́ть") + " — leave regularly"],
      ])
      + "<p>Signal words like " + ru("часто") + " (often), " + ru("обычно") + " (usually), and " + ru("всегда") + " (always) call for the <b>imperfective</b>. A single finished arrival (" + ru("вчера, только что, три минуты назад") + ") or a single future arrival (" + ru("сегодня вечером, во вторник, через пять минут") + ") calls for the <b>perfective</b>:</p>"
      + exl([("Я приехал в Минск вчера.", "One completed arrival → perfective приехал."),
             ("Я сегодня не приеду. · Я приеду на вокзал во вторник.", "One future trip → perfective приеду."),
             ("Я только что пришёл / приехал.", "Just arrived (completed result) → perfective."),
             ("Я часто приезжаю в этот город.", "Repeated habit (часто) → imperfective приезжаю."),
             ("Он обычно приезжает сюда вечером.", "Habit (обычно) → imperfective приезжает."),
             ("Я всегда захожу в Старбакс по дороге в офис.", "Habit (всегда) → imperfective захожу."),
             ("Вы придёте сегодня к нам? — Прости, я не смогу прийти вечером.", "One future visit → придёте / прийти."),
             ("Я пришёл три минуты назад. · Через пять минут придёт мой друг. · Никто не пришёл к нам домой.", "Single events → пришёл / придёт.")])
      + "<p><b>Key conjugations to know cold:</b></p>"
      + t(["Person", ru("прийти́") + " (pf. future)", ru("прие́хать") + " (pf. future)", ru("приезжа́ть") + " (impf. present)", ru("заходи́ть") + " (impf. present)"], [
        ["я", ru("приду́"), ru("прие́ду"), ru("приезжа́ю"), ru("захожу́")],
        ["ты", ru("придёшь"), ru("прие́дешь"), ru("приезжа́ешь"), ru("захо́дишь")],
        ["он / она", ru("придёт"), ru("прие́дет"), ru("приезжа́ет"), ru("захо́дит")],
        ["мы", ru("придём"), ru("прие́дем"), ru("приезжа́ем"), ru("захо́дим")],
        ["вы", ru("придёте"), ru("прие́дете"), ru("приезжа́ете"), ru("захо́дите")],
        ["они", ru("приду́т"), ru("прие́дут"), ru("приезжа́ют"), ru("захо́дят")],
      ])
      + "<p>Notice the consonant mutation in " + ru("заходить") + " (and " + ru("приходить, уходить") + "): " + ru("д → ж") + " in the " + ru("я") + " form only (" + ru("я захожу, прихожу, ухожу") + "), then back to " + ru("д") + " (" + ru("ты заходишь, он заходит") + ").</p>"})

    # Step 6
    S.append({"h": "Step 6 · Preposition pairs: to ↔ from (в–из, на–с, к–от)", "open": False, "html":
      "<p>In Russian, the preposition for <b>where from</b> (" + ru("отку́да?") + ", always <b>genitive</b>) is locked to the preposition for <b>where to</b> (" + ru("куда́?") + "). You cannot mix them:</p>"
      + t(["Where to? (куда?)", "Where from? (откуда? + genitive)", "Example pair"], [
        [ru("в") + " + accusative (enclosed places, cities, countries)", ru("из") + " + genitive", ru("в банк ↔ из банка · в Минск ↔ из Минска · в магазин ↔ из магазина")],
        [ru("на") + " + accusative (events, open places, work, station, farm)", ru("с") + " + genitive", ru("на концерт ↔ с концерта · на работу ↔ с работы · на ферму ↔ с фермы")],
        [ru("к") + " + dative (people, or approaching a building)", ru("от") + " + genitive", ru("к другу ↔ от друга · к банку ↔ от банка · к врачу ↔ от врача")],
      ])
      + exl([("Я еду на концерт. ↔ Я еду с концерта.", "Event takes на (acc.) → return takes с (gen.)."),
             ("Я заехал в банк. ↔ Я уехал из банка.", "Building takes в (acc.) → leaving takes из (gen.)."),
             ("Я подошёл к отелю. ↔ Я отошёл от отеля.", "Approaching takes к (dat.) → moving away takes от (gen.).")])
      + "<p><b>Shortcut:</b> if a place takes " + ru("на") + " (" + ru("на работу, на вокзал, на концерт, на почту, на ферму, на площадь") + "), leaving it ALWAYS takes " + ru("с") + " (" + ru("с работы, с вокзала, с концерта, с почты, с фермы, с площади") + "), never " + ru("из") + ".</p>"})

    # Step 7
    S.append({"h": "Step 7 · Past tense of идти: шёл, шла, шло, шли", "open": False, "html":
      "<p>The past tense of " + ru("идти") + " is completely irregular — it uses a different stem, " + ru("шл-") + " (with a fleeting " + ru("ё") + " in the masculine singular):</p>"
      + t(["Gender / Number", ru("идти"), ru("пойти"), ru("прийти"), ru("выйти") + " (stress on вы́-!)"], [
        ["он (masculine)", ru("шёл"), ru("пошёл"), ru("пришёл"), ru("вы́шел")],
        ["она (feminine)", ru("шла"), ru("пошла́"), ru("пришла́"), ru("вы́шла")],
        ["оно (neuter)", ru("шло"), ru("пошло́"), ru("пришло́"), ru("вы́шло")],
        ["они (plural)", ru("шли"), ru("пошли́"), ru("пришли́"), ru("вы́шли")],
      ])
      + "<p>Every single prefixed " + ru("-йти") + " verb follows the exact same past pattern: " + ru("ушёл / ушла / ушли") + ", " + ru("вошёл / вошла / вошли") + ", " + ru("зашёл / зашла") + ", " + ru("дошёл / дошла") + ", " + ru("перешёл / перешла") + ", " + ru("подошёл / подошла") + ", " + ru("отошёл / отошла") + ", " + ru("прошёл / прошла") + ", " + ru("обошёл / обошла") + ".</p>"
      + "<p>Why does " + ru("вы́шел") + " have " + ru("е") + " instead of " + ru("ё") + "? Because " + ru("ё") + " only appears under stress, and " + ru("вы́-") + " steals the stress!</p>"
      + "<p>By contrast, " + ru("-ехать") + " is completely regular in the past: " + ru("поехал, поехала, поехало, поехали") + "; " + ru("приехал, приехала, приехали") + "; " + ru("подъехал, объехал") + ".</p>"})

    # Step 8
    S.append({"h": "Step 8 · Dialogues from your lesson + Summary", "open": False, "html":
      "<p>Read these four dialogues from your tutor session out loud and watch how the prefixes, prepositions, and tenses fit together.</p>"
      + "<p><b>Dialogue 1 · Going to Brest</b></p>"
      + exl([("— Куда сегодня пойдёшь? — Я поеду в Брест.", "“Where are you heading today?” “I’ll drive/go to Brest.”"),
             ("— С кем ты едешь в Брест? — Я еду с другом.", "“Who are you going to Brest with?” “I’m going with a friend.” (с другом / со своим другом)"),
             ("— Я могу поехать с вами? — Конечно. Давай.", "“Can I come with you (two)?” “Of course. Come on.”")])
      + "<p><b>Dialogue 2 · Yesterday’s trip to the store</b></p>"
      + exl([("— Куда вы ездили вчера? — Я ездил в магазин.", "Round trip yesterday → ездили / ездил."),
             ("— Что вы купили там? — Я купил блины и пельмени.", "“What did you buy there?” “I bought blini and pelmeni.”"),
             ("— Отлично. Куда вы заехали по дороге в магазин? — Я заехал в ресторан.", "“Where did you stop by on the way to the store?” “I stopped by a restaurant.”")])
      + "<p><b>Dialogue 3 · At a conference in Las Vegas</b></p>"
      + exl([("— Что вы делаете в Лас-Вегасе? — Я на конференции.", "“What are you doing in Las Vegas?” “I’m at a conference.”"),
             ("— Сколько дней длится конференция? — Ваши коллеги тоже там? — Только я.", "длится (“lasts”) is more natural than будет here.")])
      + "<p><b>Dialogue 4 · Arriving in Minsk</b></p>"
      + exl([("— Когда ты приехал? — Я приехал в субботу.", "One completed arrival → приехал."),
             ("— Сколько дней ты будешь в Минске? — Одиннадцать дней.", "“How many days will you be in Minsk?” “Eleven days.”"),
             ("— Куда ты поедешь потом? — Я поеду в Латвию. Потом в Эстонию.", "Future one-time trips → поедешь / поеду."),
             ("— С кем ты приехал? — С дочерью.", "с + instrumental: дочь → с дочерью."),
             ("— Я рекомендую вам зайти в хороший бар по дороге в отель. — Какой? Как называется? — Он называется «Лукашенко». — Спасибо. Увидимся.", "зайти в + accusative = drop into; по дороге в + accusative = on the way to.")])
      + "<p class='sum'><b>Summary:</b> " + ru("пойти / поехать") + " = set off / one-time future / weather starting (" + ru("пошёл дождь") + "); " + ru("ездил") + " = completed round trip.</p>"
      + "<p class='sum'>The 11 prefixes: " + ru("при-") + " (arrive), " + ru("у-") + " (leave), " + ru("в-") + " (enter), " + ru("вы-") + " (exit), " + ru("за-") + " (stop by), " + ru("до-") + " (reach), " + ru("пере-") + " (cross / move), " + ru("под-") + " (approach), " + ru("от-") + " (move away), " + ru("про-") + " (past / along / through), " + ru("об-") + " (around).</p>"
      + "<p class='sum'>Spelling & stress: " + ru("ъ") + " in " + ru("въехать, подъехать, отъехать, объехать") + "; " + ru("-о-") + " in " + ru("войти, подойти, отойти, обойти") + "; stress always on " + ru("вы́-") + " (" + ru("вы́йти, вы́шел") + "); past of " + ru("идти") + " is " + ru("шёл, шла, шло, шли") + ".</p>"
      + "<p class='sum'>Preposition pairs: " + ru("в ↔ из") + ", " + ru("на ↔ с") + ", " + ru("к ↔ от") + ". One-time = " + ru("приехал / зашёл") + "; habitual (" + ru("часто, обычно, всегда") + ") = " + ru("приезжаю / захожу") + ".</p>"})

    def it(part, sub, k, s, w, ans, d, ex, tr, gl=None, **extra):
        item = {"part": part, "sub": sub, "k": k, "w": w, "s": s, "base": extra.pop("base", w), "a": ans, "d": d,
                "ex": ex, "translation": tr, "glosses": gl or []}
        item.update(extra)
        return item

    PA = "A · пойти / поехать, ездить, and past шёл / шла / шли"
    PB = "B · The 11 prefixes, prepositions, cases, and ъ / вы́-"
    PC = "C · One-time vs. habitual, в↔из / на↔с / к↔от, and dialogues"

    EX = [
     # ===== Part A (14) =====
     it("A", PA, "pref_po", "— Что ты будешь делать завтра? — Я ___ на машине в горы.", "поехать", "поеду",
        ["еду", "езжу", "поехал"],
        "A one-time future trip by vehicle uses the perfective future of поехать: я поеду. (Step 1)",
        "“What will you do tomorrow?” “I’ll drive to the mountains.”"),
     it("A", PA, "pref_po", "— Где вы будете отдыхать летом? — Мы ___ в Калифорнию.", "поехать", "поедем",
        ["едем", "ездим", "пойдём"],
        "Summer trip to California (by vehicle/plane) in the future: мы поедем. (Step 1)",
        "“Where will you vacation in summer?” “We’ll go to California.”"),
     it("A", PA, "pref_po", "— Марина дома? — Нет, она ___ пешком в магазин.", "пойти", "пошла",
        ["пришла", "уехала", "ходила"],
        "She set off on foot and is still out: feminine past of пойти = пошла. (Steps 1 and 7)",
        "“Is Marina home?” “No, she went to the store on foot.”", ["пешком: on foot"]),
     it("A", PA, "pref_po", "— Можно попросить Ивана к телефону? — Его нет дома, он ___ в спортзал на машине.", "поехать", "поехал",
        ["ездил", "едет", "приехал"],
        "He drove off to the gym and hasn’t come back yet: поехал. Ездил would mean he went and already returned. (Step 1)",
        "“May I speak to Ivan?” “He’s not home, he drove to the gym.”"),
     it("A", PA, "pref_po", "Утром мы ___ на машине в парк, а потом в кино.", "поехать", "поехали",
        ["ездили", "едем", "поедем"],
        "A sequence of completed past trips uses по-: утром мы поехали в парк, а потом в кино. (Step 1)",
        "In the morning we drove to the park, and then to the movies."),
     it("A", PA, "pref_po", "Обычно я езжу на работу на машине, но сегодня я ___ на автобусе.", "поехать", "поеду",
        ["езжу", "еду", "ездил"],
        "Habitual = езжу; today’s one-time future trip by bus = поеду. (Step 1)",
        "Usually I drive to work, but today I’ll take the bus.", alt=["поехал"]),
     it("A", PA, "pref_po", "Час назад в Минске ___ дождь.", "пойти", "пошёл",
        ["шёл", "пошла", "пришёл"],
        "Weather starting (“it started raining”) uses пойти; дождь is masculine → пошёл дождь. (Steps 1 and 7)",
        "An hour ago it started raining in Minsk."),
     it("A", PA, "pref_po", "Я думаю, через пять минут ___ снег.", "пойти", "пойдёт",
        ["идёт", "пошёл", "придёт"],
        "Future “it will start snowing” uses perfective future of пойти: пойдёт снег. (Step 1)",
        "I think it will start snowing in five minutes."),
     it("A", PA, "pref_po", "Ты не хочешь сегодня ___ в Ростикс?", "пойти", "пойти",
        ["идти", "ходить", "прийти"],
        "After хотеть for a one-time outing on foot, use perfective пойти: хочешь пойти в Ростикс? (Step 1)",
        "Don’t you want to go to Rostics today?"),
     it("A", PA, "pref_po", "— Куда вы ___ вчера? — Я ездил в магазин.", "ездить", "ездили",
        ["поехали", "ехали", "приехали"],
        "Asking about a completed round trip yesterday (went and came back) uses ездить: куда вы ездили вчера? (Step 1)",
        "“Where did you go yesterday?” “I went to the store.”"),
     it("A", PA, "pref_po", "Извини, я не ___ с вами на премьеру фильма.", "пойти", "пойду",
        ["иду", "хожу", "пошёл"],
        "Refusing a one-time future outing: я не пойду с вами. (Step 1)",
        "Sorry, I won’t go with you to the movie premiere."),
     it("A", PA, "pref_past", "Вчера вечером мы ___ по улице и разговаривали.", "идти", "шли",
        ["шёл", "шла", "поехали"],
        "Past plural of идти (in progress): мы шли. (Step 7)",
        "Yesterday evening we were walking along the street and talking."),
     it("A", PA, "pref_past", "Дочь ___ из дома в восемь утра.", "выйти", "вышла",
        ["вышел", "вышли", "вошла"],
        "Feminine past of выйти: она вышла (stress locked on вы́-). Из дома = out of the house. (Steps 4 and 7)",
        "My daughter left the house at eight in the morning."),
     it("A", PA, "pref_past", "Друг ___ три минуты назад, мы пьём чай.", "прийти", "пришёл",
        ["пришла", "пришли", "придёт"],
        "Masculine past of прийти: он пришёл (same stem as шёл). (Step 7)",
        "My friend arrived three minutes ago; we’re drinking tea."),

     # ===== Part B (14) =====
     it("B", PB, "pref_11", "Мы ___ в комнату и закрыли дверь.", "войти", "вошли",
        ["вышли", "пришли", "ушли"],
        "В- / во- = enter (into a room: в комнату, accusative). Plural past: вошли. (Steps 2, 3 and 7)",
        "We walked into the room and closed the door."),
     it("B", PB, "pref_11", "После работы я ___ из банка в шесть часов.", "выйти", "вышел",
        ["вошёл", "пришёл", "зашёл"],
        "Вы- = exit / step out (+ из + genitive: из банка). Stress stays on вы́-, so вы́шел with е, not ё. (Steps 3, 4 and 7)",
        "After work I walked out of the bank at six o’clock."),
     it("B", PB, "pref_11", "Куда вы ___ по дороге в магазин? — В ресторан.", "заехать", "заехали",
        ["уехали", "приехали", "выехали"],
        "За- = stop by / drop in on the way (по дороге). (Steps 2 and 3)",
        "“Where did you stop by on the way to the store?” “A restaurant.”"),
     it("B", PB, "pref_11", "Как ___ до резиденции Лукашенко?", "дойти", "дойти",
        ["подойти", "пройти", "перейти"],
        "До- = reach a destination, always paired with до + genitive (до резиденции). (Steps 2 and 3)",
        "How do I walk to Lukashenko’s residence?"),
     it("B", PB, "pref_11", "Осторожно, здесь нужно ___ улицу.", "перейти", "перейти",
        ["пройти", "обойти", "дойти"],
        "Пере- = cross from one side to the other; takes a direct object in the accusative: перейти улицу. (Steps 2 and 3)",
        "Careful, you need to cross the street here."),
     it("B", PB, "pref_11", "В прошлом году они ___ в Москву.", "переехать", "переехали",
        ["приехали", "уехали", "проехали"],
        "Пере- + в/на + accusative also means to move residence (German: umziehen): переехали в Москву. (Steps 2 and 3)",
        "Last year they moved to Moscow."),
     it("B", PB, "pref_11", "___, пожалуйста, к окну — посмотри на оленей.", "подойти", "Подойди",
        ["Отойди", "Зайди", "Дойди"],
        "Под- = approach, come up to (+ к + dative: к окну). Imperative: подойди. (Steps 2 and 3)",
        "Come over to the window, please — look at the deer.", ["олень: deer"]),
     it("B", PB, "pref_11", "Такси ___ прямо к отелю.", "подъехать", "подъехало",
        ["подехало", "отъехало", "въехало"],
        "Под- + ехать needs the hard sign ъ: подъехать (+ к + dative: к отелю). Такси is neuter → подъехало. (Steps 3 and 4)",
        "The taxi drove right up to the hotel."),
     it("B", PB, "pref_11", "Автобус уже ___ от отеля, мы опоздали.", "отъехать", "отъехал",
        ["подъехал", "отехал", "въехал"],
        "От- = move away from (+ от + genitive: от отеля), and needs the hard sign ъ before е: отъехал. (Steps 3 and 4)",
        "The bus already pulled away from the hotel; we’re late."),
     it("B", PB, "pref_11", "Мы ___ мимо банка и повернули налево.", "проехать", "проехали",
        ["переехали", "объехали", "доехали"],
        "Про- + мимо + genitive = drive past (German: vorbeifahren): проехали мимо банка. (Steps 2 and 3)",
        "We drove past the bank and turned left.", ["повернуть налево: to turn left"]),
     it("B", PB, "pref_11", "Чтобы не стоять в пробке, мы ___ город по объездной.", "объехать", "объехали",
        ["обеехали", "переехали", "проехали"],
        "Об- = go around / bypass (+ direct object accusative: город), with hard sign ъ: объехали. (Steps 3 and 4)",
        "So we wouldn’t sit in traffic, we drove around the city on the bypass.", ["пробка: traffic jam"]),
     it("B", PB, "pref_11", "Машина ___ на площадь и остановилась.", "въехать", "въехала",
        ["вехала", "выехала", "уехала"],
        "В- + ехать takes the hard sign ъ: въехать (+ в/на + accusative: на площадь). (Steps 3 and 4)",
        "The car drove onto the square and stopped."),
     it("B", PB, "pref_11", "Мы медленно ___ по мосту над Березиной.", "проехать", "проехали",
        ["переехали", "доехали", "отъехали"],
        "Про- + по + dative (по мосту) = go along / over a stretch. (Step 3)",
        "We drove slowly across the bridge over the Berezina."),
     it("B", PB, "pref_11", "Вечером все гости ___ с работы домой.", "уйти", "ушли",
        ["пришли", "вошли", "зашли"],
        "У- = leave (+ из/с + genitive: с работы). Plural past of уйти = ушли. (Steps 2, 3 and 7)",
        "In the evening all the guests left work for home."),

     # ===== Part C (12) =====
     it("C", PC, "pref_asp", "Я часто ___ в этот город по работе.", "приезжать", "приезжаю",
        ["приеду", "приехал", "прихожу"],
        "Часто (often) marks a repeated habit → imperfective приезжаю (by vehicle). (Step 5)",
        "I often come to this city for work."),
     it("C", PC, "pref_asp", "Я ___ в Минск вчера вечером.", "приехать", "приехал",
        ["приезжаю", "приеду", "приезжал"],
        "One completed arrival yesterday (вчера) → perfective past приехал. (Step 5)",
        "I arrived in Minsk yesterday evening."),
     it("C", PC, "pref_asp", "Я всегда ___ в Старбакс по дороге в офис.", "заходить", "захожу",
        ["зайду", "зашёл", "заходишь"],
        "Всегда (always) marks a habit → imperfective present захожу (note д → ж in the я form). (Step 5)",
        "I always stop by Starbucks on the way to the office."),
     it("C", PC, "pref_asp", "Вы ___ сегодня к нам на ужин?", "прийти", "придёте",
        ["приходите", "пришли", "приедем"],
        "One future visit today (on foot): perfective future of прийти = вы придёте (no й in приду/придёте). (Steps 4 and 5)",
        "Will you come over to our place for dinner today?"),
     it("C", PC, "pref_asp", "Прости, я не смогу ___ вечером — много работы.", "прийти", "прийти",
        ["притти", "приду", "приходить"],
        "Infinitive after смогу for a single visit: прийти (spelled with й, never *притти). (Steps 4 and 5)",
        "Sorry, I won’t be able to come in the evening — lots of work."),
     it("C", PC, "pref_asp", "Он обычно ___ сюда вечером после семи.", "приезжать", "приезжает",
        ["приедет", "приехал", "придёт"],
        "Обычно (usually) signals a habit → imperfective приезжает. (Step 5)",
        "He usually arrives here in the evening after seven."),
     it("C", PC, "pref_asp", "Я ___ на вокзал во вторник утром.", "приехать", "приеду",
        ["приезжаю", "приехал", "приду"],
        "One planned future arrival on Tuesday (by vehicle): perfective future я приеду. (Step 5)",
        "I’ll arrive at the train station on Tuesday morning."),
     it("C", PC, "pref_pair", "Я еду на концерт. Через два часа я еду ___ концерта.", "с", "с",
        ["из", "от", "на"],
        "Preposition pair: на ↔ с (+ genitive). Going to: на концерт; coming back from: с концерта. (Step 6)",
        "I’m going to a concert. Two hours later I’m coming back from the concert."),
     it("C", PC, "pref_pair", "Утром он вошёл в банк, а через десять минут вышел ___ банка.", "из", "из",
        ["с", "от", "в"],
        "Preposition pair: в ↔ из (+ genitive). Entering: в банк; exiting: из банка. (Step 6)",
        "In the morning he walked into the bank, and ten minutes later walked out of the bank."),
     it("C", PC, "pref_pair", "Она подошла к врачу, а потом отошла ___ врача.", "от", "от",
        ["из", "с", "до"],
        "Preposition pair: к ↔ от (+ genitive). Approaching a person: к врачу; moving away: от врача. (Step 6)",
        "She walked up to the doctor, and then stepped away from the doctor."),
     it("C", PC, "pref_dial", "— С кем ты приехал в Минск? — Я приехал с ___.", "дочь", "дочерью",
        ["дочь", "дочери", "дочерей"],
        "С + instrumental: дочь → с дочерью (feminine -ь noun takes -ью). (Step 8)",
        "“Who did you arrive in Minsk with?” “I arrived with my daughter.”"),
     it("C", PC, "pref_dial", "— Сколько дней ___ конференция в Лас-Вегасе? — Три дня.", "длиться", "длится",
        ["приходит", "уходит", "едет"],
        "For how long an event lasts, длится (“lasts”) is more natural than будет. (Step 8)",
        "“How many days does the conference in Las Vegas last?” “Three days.”"),
    ]

    assert len(EX) == 40, len(EX)
    ss = [e["s"] for e in EX]
    assert len(ss) == len(set(ss)), [s for s in ss if ss.count(s) > 1]
    for i, e in enumerate(EX):
        assert e["a"] not in e["d"], e
        for al in e.get("alt", []):
            assert al not in e["d"], (e["s"], al)
        assert len(e["d"]) == 3, e
        assert "Step" in e["ex"], e["s"]
        if i > 0:
            assert EX[i]["a"].lower() != EX[i-1]["a"].lower(), ("back-to-back identical answer", i, EX[i]["a"])

    return {
      "id": "LP",
      "title": "Verbs of motion with prefixes",
      "goal": "By the end you'll use пойти / поехать for setting off and future trips, pick all 11 motion prefixes with their prepositions and cases, spell hard-sign forms (въехать, подъехать, отъехать, объехать), distinguish one-time приехать from habitual приезжать, and match в↔из, на↔с, к↔от.",
      "minutes": "20–25 min to read, then %d exercises" % len(EX),
      "sections": S,
      "parts": {"A": PA, "B": PB, "C": PC},
      "practice": {
        "title": "Now use it: write to your tutor",
        "text": "Answer in chat: Расскажи о своей последней поездке. Write 6 short sentences: one with поехал / пошёл (setting off), one with ездил (round trip), one with заехал по дороге (stopped by on the way), one with подошёл к / подъехал к, one with прошёл мимо or перешёл, and one with часто приезжаю / всегда захожу (habit).",
        "examples": ["Вчера утром я поехал в город.", "В субботу мы ездили на рынок.", "По дороге домой я заехал на заправку.", "Я подъехал к магазину в десять.", "Мы проехали мимо церкви.", "Я всегда захожу в кофейню по дороге в офис."]
      },
      "exercises": EX,
    }
