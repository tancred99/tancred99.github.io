# Lesson LN: negative pronouns and adverbs (the ни- series).
# Double negation, declension of никто / ничто / никакой, the mid-preposition split (ни с кем),
# никогда / нигде / никуда (где vs куда), никакой + genitive after negation, short answers, ни одного.
# Imported by lessons_src.py. Placed after LI, before the L10 placeholder.
# L10–L12 stay reserved and are not renumbered.

def build(t, ru, exl):
    def rv(inner, hint="Say each word out loud first. Then check the stress:"):
        return ('<div class="rv nostress"><div class="rvbar"><span class="rvh">%s</span>'
                '<button type="button" class="sbtn" data-rv="1" aria-pressed="false">Show stress ´</button></div>%s</div>') % (hint, inner)

    S = []

    S.append({"h": "Step 1 · Nobody, nothing, never: the double negative", "open": True, "html":
      "<p>Russian builds its <b>negative pronouns</b> and <b>negative adverbs</b> (" + ru("отрицательные местоимения") + " and " + ru("отрицательные наречия") + ") by putting " + ru("ни-") + " in front of a question word: " + ru("кто → никто") + ", " + ru("что → ничто") + ", " + ru("когда → никогда") + ", " + ru("где → нигде") + ", " + ru("куда → никуда") + ", " + ru("какой → никакой") + ".</p>"
      + "<p><b>The rule:</b> a " + ru("ни-") + " word never works alone. The verb must also carry " + ru("не") + ". Two negatives do <b>not</b> cancel out — they reinforce each other.</p>"
      + t(["German / English (one negative)", "Russian (ни- word + не)"], [
        ["<i>Ich habe niemanden gesehen.</i> · I saw nobody.", ru("Я никого не видел.")],
        ["<i>Niemand hat mich angerufen.</i> · Nobody called me.", ru("Никто мне не звонил.")],
        ["<i>Ich weiß nichts darüber.</i> · I know nothing about it.", ru("Я ничего не знаю об этом.")],
        ["<i>Wir sind heute nirgendwohin gegangen.</i> · We didn’t go anywhere today.", ru("Мы никуда сегодня не ходили.")],
      ])
      + "<p>German and standard English allow only <b>one</b> negative word per clause (<i>niemanden</i> already does the job, so no <i>nicht</i>). Russian is the opposite: every " + ru("ни-") + " word is paired with " + ru("не") + " on the verb, and you can stack as many " + ru("ни-") + " words as you like:</p>"
      + exl([("Я никогда никому ничего не говорил.", "I never told anybody anything. (three ни- words, one не)"),
             ("Никто мне не звонил вчера.", "Nobody called me yesterday."),
             ("Я ничего не видел.", "I didn’t see anything."),
             ("Мы ни о чём не говорили на встрече.", "We didn’t talk about anything at the meeting.")])
      + "<p><b>Agreement.</b> " + ru("никто") + " as the <b>subject</b> (nominative) takes a <b>masculine singular</b> verb, even when the people meant are women: " + ru("Никто не пришёл.") + " · " + ru("Никто из девушек не позвонил.") + " Same rule you learned for " + ru("кто-то") + " in " + '<button type="button" class="xlink" data-lopen="LI" style="background:none;border:0;padding:0;font:inherit;color:inherit;text-decoration:underline;cursor:pointer">Indefinite pronouns</button>' + ".</p>"
      + "<p><b>Stress.</b> In this series " + ru("ни-") + " is never stressed: " + ru("никто́, ничего́, никогда́, нигде́, никуда́, никако́й") + ". (A stressed " + ru("не́-") + " belongs to a different series — see Step 7.)</p>"
      + '<p class="tip"><b>German hook.</b> Think of ' + ru("не") + " as a switch on the verb that must be flipped whenever a " + ru("ни-") + " word is in the clause. <i>niemand / nichts / nie / nirgends / nirgendwohin / kein</i> = " + ru("никто / ничто (ничего) / никогда / нигде / никуда / никакой") + ", each <b>plus</b> " + ru("не") + ". Russian sounds like “I did <u>not</u> see <u>nobody</u>,” and in Russian that is the only correct way.</p>"})

    S.append({"h": "Step 2 · Declension: никто and ничто", "open": False, "html":
      "<p>" + ru("никто") + " declines exactly like " + ru("кто") + ", and " + ru("ничто") + " like " + ru("что") + ". " + ru("ни-") + " is just glued to the front.</p>"
      + rv(t(["Case " + ru("(падеж)"), "Question", ru("никто") + " (nobody)", ru("ничто") + " (nothing)"], [
        ["nominative " + ru("(именительный)") + " — subject", ru("кто? что?"), ru("никто"), ru("ничто")],
        ["genitive " + ru("(родительный)"), ru("кого? чего?"), ru("никого"), ru("ничего")],
        ["dative " + ru("(дательный)") + " — indirect object", ru("кому? чему?"), ru("никому"), ru("ничему")],
        ["accusative " + ru("(винительный)") + " — direct object", ru("кого? что?"), ru("никого"), ru("ничего") + " (after " + ru("не") + ")"],
        ["instrumental " + ru("(творительный)"), ru("кем? чем?"), ru("никем"), ru("ничем")],
        ["prepositional " + ru("(предложный)"), ru("о ком? о чём?"), ru("ни о ком"), ru("ни о чём")],
      ]))
      + "<p><b>Pick the case the verb wants</b>, exactly as with a noun, then use that form of " + ru("никто / ничто") + ":</p>"
      + t(["Verb + case", "Example", "Meaning"], [
        [ru("звонить") + " + dative", ru("Я никому не звонил."), "I didn’t call anybody."],
        [ru("видеть") + " + accusative (animate = genitive form)", ru("Я никого не видел в клубе."), "I didn’t see anybody at the club."],
        [ru("знать") + " + accusative → " + ru("ничего"), ru("Я ничего не знаю об этом."), "I don’t know anything about it."],
        [ru("дарить") + " + dative (to whom)", ru("Я никому не дарил подарки в этом году."), "I didn’t give anybody presents this year."],
        [ru("интересоваться") + " + instrumental", ru("Он ничем не интересуется."), "He isn’t interested in anything."],
        [ru("бояться") + " + genitive", ru("Я ничего не боюсь."), "I’m not afraid of anything."],
      ])
      + "<p><b>Two things to notice.</b></p>"
      + "<p>1. " + ru("никого") + " is both genitive and animate accusative (people and animals), just like " + ru("кого") + ". So " + ru("видеть кого? → никого не видел") + ".</p>"
      + "<p>2. For “nothing” as a direct object you say " + ru("ничего") + ", not " + ru("ничто") + ": " + ru("Я ничего не видел.") + " This is the <b>genitive of negation</b> — after " + ru("не") + " Russian likes the genitive (compare " + ru("нет времени, нет денег") + "). Even as a subject, everyday speech says " + ru("Ничего не случилось") + " (nothing happened). " + ru("ничто") + " as a subject is bookish: " + ru("Ничто не вечно.") + " (Nothing lasts forever.)</p>"
      + '<p class="tip"><b>Bonus.</b> On its own, ' + ru("ничего") + " also means “okay, not bad”: " + ru("Как дела? — Ничего.") + " And " + ru("Ничего!") + " = “Never mind / No problem.”</p>"})

    S.append({"h": "Step 3 · The preposition goes in the middle: ни с кем", "open": False, "html":
      "<p>When a preposition is needed, it does not go in front of " + ru("никто / ничто / никакой") + ". It <b>splits</b> the word: " + ru("ни") + " + preposition + the declined pronoun, written as <b>three separate words</b>. You already saw the same thing with " + ru("кое с кем") + " in " + '<button type="button" class="xlink" data-lopen="LI" style="background:none;border:0;padding:0;font:inherit;color:inherit;text-decoration:underline;cursor:pointer">Indefinite pronouns</button>' + ".</p>"
      + rv(t(["Preposition + case", "Wrong", "Right", "Example"], [
        [ru("с") + " + instrumental", ru("*с никем"), ru("ни с кем"), ru("Мы ни с кем не виделись вчера.")],
        [ru("о") + " + prepositional", ru("*о ничём"), ru("ни о чём"), ru("Мы ни о чём не говорили на встрече.")],
        [ru("о") + " + prepositional", ru("*о ником"), ru("ни о ком"), ru("Она ни о ком не думает.")],
        [ru("у") + " + genitive", ru("*у никого"), ru("ни у кого"), ru("Я ни у кого не был в гостях.")],
        [ru("к") + " + dative", ru("*к никому"), ru("ни к кому"), ru("Я ни к кому не ходил.")],
        [ru("от") + " + genitive", ru("*от никого"), ru("ни от кого"), ru("У меня нет новостей ни от кого.")],
        [ru("на") + " + accusative", ru("*на ничто"), ru("ни на что"), ru("Он ни на что не жалуется.")],
        [ru("в") + " + accusative", ru("*в никакой"), ru("ни в какой"), ru("Мы не пойдём ни в какой ресторан.")],
      ]))
      + "<p>The verb still takes " + ru("не") + ", and the pronoun is still in the case the preposition governs: " + ru("с") + " → instrumental (" + ru("кем") + "), " + ru("о") + " → prepositional (" + ru("чём") + "), " + ru("у") + " → genitive (" + ru("кого") + ").</p>"
      + "<p>Without a preposition there is no split: " + ru("никого, никому, ничего") + " stay one word.</p>"
      + '<p class="tip"><b>German hook.</b> German keeps the preposition outside: <i>mit niemandem, über nichts, bei niemandem</i>. Russian tucks it inside: ' + ru("ни с кем, ни о чём, ни у кого") + ". Read " + ru("ни с кем") + " as “not-even with whom.”</p>"})

    S.append({"h": "Step 4 · никогда, нигде, никуда: где or куда?", "open": False, "html":
      "<p>Three negative adverbs come up constantly. They never decline and never take a preposition.</p>"
      + rv(t(["Adverb", "Question it answers", "Meaning", "Example"], [
        [ru("никогда"), ru("когда?") + " when?", "never", ru("Никогда не покупайте там продукты!")],
        [ru("нигде"), ru("где?") + " where? (location)", "nowhere, not anywhere", ru("Нигде не было больших зданий.")],
        [ru("никуда"), ru("куда?") + " where to? (direction)", "(to) nowhere, not anywhere", ru("Мы никуда сегодня не ходили.")],
        [ru("ниоткуда"), ru("откуда?") + " where from?", "from nowhere", ru("Я ниоткуда не жду писем.")],
      ]))
      + "<p><b>The test is the question word, not the case.</b> Ask yourself whether the sentence answers " + ru("где?") + " (being somewhere: " + ru("быть, жить, работать, лежать, стоять, видеть") + "…) or " + ru("куда?") + " (going somewhere: " + ru("идти, ходить, ехать, ездить, спешить, опаздывать") + "…).</p>"
      + t(["Question", "Short answer", "Full sentence"], [
        [ru("Где ты был?"), ru("Нигде."), ru("Он не был нигде в России.") + " (" + ru("быть") + " → " + ru("где?") + ")"],
        [ru("Куда ты ходил?"), ru("Никуда."), ru("Мы никуда сегодня не ходили.") + " (" + ru("ходить") + " → " + ru("куда?") + ")"],
        [ru("Где вы отдыхали?"), ru("Нигде."), ru("Летом мы нигде не отдыхали.")],
        [ru("Куда вы ездили?"), ru("Никуда."), ru("Летом мы никуда не ездили.")],
      ])
      + "<p>Linking " + ru("нигде") + " with the prepositional case (" + ru("в доме, на ферме") + ") and " + ru("никуда") + " with the accusative (" + ru("в дом, на ферму") + ") is a good memory aid: those are the cases " + ru("где?") + " and " + ru("куда?") + " take. But the adverbs themselves don’t decline — the verb decides.</p>"
      + "<p><b>Word order is flexible.</b> " + ru("Он нигде не был в России") + " and " + ru("Он не был нигде в России") + " are both correct. What never changes: " + ru("не") + " stays right before the verb.</p>"
      + "<p>" + ru("никогда") + " also works with the imperative: " + ru("Никогда не покупайте там продукты!") + " (Never buy groceries there!) · " + ru("Никогда не говори «никогда».") + "</p>"
      + '<p class="tip"><b>German hook.</b> This is exactly <i>nirgends / nirgendwo</i> (' + ru("нигде") + ") vs <i>nirgendwohin</i> (" + ru("никуда") + "), the same split as <i>wo</i> vs <i>wohin</i>. If German would say <i>wohin</i>, Russian says " + ru("куда / никуда") + ".</p>"})

    S.append({"h": "Step 5 · никакой: no … at all", "open": False, "html":
      "<p>" + ru("никакой") + " (“no …, not any …, none at all”) is a <b>negative adjective</b>. It agrees with its noun in gender, number and case, exactly like " + ru("какой") + ", and like every " + ru("ни-") + " word it needs " + ru("не") + " on the verb. German: <i>kein</i> (but in Russian with an extra " + ru("не") + ").</p>"
      + rv(t(["", "Masc.", "Neut.", "Fem.", "Plural"], [
        ["nominative", ru("никакой"), ru("никакое"), ru("никакая"), ru("никакие")],
        ["genitive", ru("никакого"), ru("никакого"), ru("никакой"), ru("никаких")],
        ["dative", ru("никакому"), ru("никакому"), ru("никакой"), ru("никаким")],
        ["accusative (things)", ru("никакой"), ru("никакое"), ru("никакую"), ru("никакие")],
        ["accusative (people, animals)", ru("никакого"), ru("никакое"), ru("никакую"), ru("никаких")],
        ["instrumental", ru("никаким"), ru("никаким"), ru("никакой"), ru("никакими")],
        ["prepositional", ru("ни о каком"), ru("ни о каком"), ru("ни о какой"), ru("ни о каких")],
      ]))
      + "<p><b>Genitive after negation.</b> After " + ru("не") + " + a transitive verb, and always after " + ru("нет") + ", the noun phrase goes into the <b>genitive</b>, so you hear " + ru("никаких / никакого / никакой") + " far more than the accusative:</p>"
      + exl([("Я не видел никаких машин в городе.", "I didn’t see any cars in town. (genitive plural)"),
             ("Там нет никаких ресторанов.", "There are no restaurants there at all. (нет + genitive)"),
             ("Я не встретил никаких друзей в клубе.", "I didn’t meet any friends at the club."),
             ("Я никаких студентов там не видел.", "I didn’t see any students there."),
             ("Мы не будем говорить ни о каких проблемах.", "We won’t talk about any problems. (ни о каких — split)"),
             ("Никакие политики не изменят наше мнение.", "No politicians will change our opinion. (nominative: subject)")])
      + "<p><b>Speech vs textbook.</b> In conversation you will hear " + ru("Он не купил никакую машину") + " (accusative). It is understood and common in speech, but the textbook form uses the genitive after " + ru("не") + ": " + ru("Он не купил никакой машины.") + " When in doubt, use the genitive.</p>"
      + '<p class="tip"><b>German hook.</b> <i>Ich habe keine Autos gesehen</i> → ' + ru("Я не видел никаких машин") + ". German puts the whole negation into <i>kein</i>; Russian needs " + ru("никакой") + " <b>and</b> " + ru("не") + ", and switches to the genitive.</p>"})

    S.append({"h": "Step 6 · Short answers: Никуда. Ни с кем. Ни одного.", "open": False, "html":
      "<p>In conversation the " + ru("ни-") + " word often stands alone as the whole answer. With no verb there is <b>no</b> " + ru("не") + ". The answer keeps the case (and preposition) of the question.</p>"
      + rv(t(["Question", "Short answer", "Meaning"], [
        [ru("Кто звонил?"), ru("Никто."), "Nobody."],
        [ru("Что ты купил?"), ru("Ничего."), "Nothing."],
        [ru("Кому ты звонил?"), ru("Никому."), "Nobody. (dative, like кому)"],
        [ru("Куда вы ездили?"), ru("Никуда."), "Nowhere."],
        [ru("Где ты был вчера?"), ru("Нигде. Я весь день был дома."), "Nowhere. I was home all day."],
        [ru("Когда ты был в Москве?"), ru("Никогда."), "Never."],
        [ru("С кем вы встречались сегодня?"), ru("Ни с кем."), "With nobody."],
        [ru("О чём вы говорили с друзьями?"), ru("Ни о чём особенном."), "Nothing special."],
        [ru("В какой ресторан вы собираетесь пойти?"), ru("Ни в какой."), "None (not to any restaurant)."],
      ]))
      + "<p>" + ru("Ни о чём особенном") + " is prepositional because the question was " + ru("о чём?") + ": the adjective follows (" + ru("особенном") + "). To " + ru("Что нового?") + " you answer in the genitive: " + ru("Ничего особенного.") + "</p>"
      + "<p><b>“How many? — Not a single one.”</b> To answer " + ru("Сколько у вас…?") + " with zero, Russians rarely say " + ru("Ноль") + " (that sounds like a math answer). They say " + ru("ни одного") + " (masculine or neuter) or " + ru("ни одной") + " (feminine): " + ru("один") + " in the genitive, because zero quantity takes the genitive.</p>"
      + t(["Question", "Answer"], [
        [ru("Сколько у вас собак?") + " (" + ru("собака") + ", fem.)", ru("Ни одной.")],
        [ru("Сколько у вас котов?") + " (" + ru("кот") + ", masc.)", ru("Ни одного.") + " — or, on your farm, " + ru("Слишком много!")],
        [ru("Сколько у вас коз?") + " (" + ru("коза") + ", fem.)", ru("Пока ни одной.")],
      ])
      + exl([("У меня нет ни одной собаки.", "I don’t have a single dog."),
             ("Я не пропустил ни одного урока.", "I didn’t miss a single lesson.")])
      + '<p class="tip"><b>German hook.</b> ' + ru("ни одного / ни одной") + " = <i>kein einziger / keine einzige</i>. Like German, Russian would rather say “not a single one” than “zero.”</p>"})

    S.append({"h": "Step 7 · Exceptions and notes", "open": False, "html":
      "<p>A short box to check before you lock in a form.</p>"
      + rv(t(["Trap", "Right form", "Why"], [
        ["Forgetting " + ru("не"), ru("Я никого не видел.") + " (not *" + ru("Я никого видел") + ")",
         "Every " + ru("ни-") + " word needs " + ru("не") + " on the verb. Only a one-word answer with no verb drops it."],
        [ru("-нибудь / -то") + " after " + ru("не"), ru("Я ничего не купил.") + " (not *" + ru("не купил что-нибудь") + ")",
         "A negated verb takes the " + ru("ни-") + " series, not an indefinite."],
        [ru("*с никем, *о ничём"), ru("ни с кем, ни о чём, ни у кого"), "The preposition goes in the middle (Step 3)."],
        [ru("*ни куда, *ни где"), ru("никуда, нигде, никогда"), "The adverbs are written as one word. Only " + ru("ни") + " + preposition + pronoun is split."],
        [ru("нечего / некого") + " (stressed " + ru("не́-") + ")", ru("Мне нечего делать.") + " · " + ru("Мне некого спросить."),
         "A different series: “there is nothing / nobody <b>to</b> …” + infinitive, with the person in the dative and <b>no</b> " + ru("не") + " on the verb. Compare " + ru("Я ничего не делаю") + " (I’m not doing anything). Just recognize it for now."],
        [ru("ни … ни …"), ru("У меня нет ни собаки, ни кошки."), "“neither … nor …”. The verb still has " + ru("не") + " (or " + ru("нет") + ")."],
        [ru("ни разу"), ru("Я ни разу не был в Москве."), "“not once.” Like " + ru("никогда") + ", it needs " + ru("не") + "."],
      ]))
      + "<p><b>From your notes: maybe, possibly, probably.</b></p>"
      + t(["Word", "Meaning", "Example"], [
        [ru("может быть"), "maybe — the everyday word", ru("Может быть, я приеду в субботу.")],
        [ru("возможно"), "possibly, perhaps; also “it’s possible”", ru("Возможно, он прав.") + " · " + ru("Это возможно.")],
        [ru("вероятно"), "<b>probably</b> (more likely than not)", ru("Он, вероятно, уже дома.")],
      ])
      + "<p>" + ru("возможно") + " is not “probably” — it is weaker, like German <i>möglicherweise</i>. " + ru("вероятно") + " is <i>wahrscheinlich</i>. " + ru("может быть") + " is <i>vielleicht</i>. All three are set off with commas.</p>"})

    S.append({"h": "Step 8 · Summary", "open": False, "html":
      "<p class=\"sum\">The series is " + ru("никто, ничто (ничего), никогда, нигде, никуда, ниоткуда, никакой") + ": " + ru("ни-") + " + a question word.</p>"
      + "<p class=\"sum\">Every " + ru("ни-") + " word needs " + ru("не") + " on the verb: " + ru("Я никого не видел.") + " Stack as many as you like: " + ru("Я никогда никому ничего не говорил.") + " " + ru("никто") + " as subject takes a masculine singular verb.</p>"
      + "<p class=\"sum\">Decline " + ru("никто / ничто") + " like " + ru("кто / что") + ": " + ru("никого, никому, никем, ни о ком; ничего, ничему, ничем, ни о чём") + ". Use " + ru("ничего") + " (genitive) for “nothing” as an object.</p>"
      + "<p class=\"sum\">A preposition splits the word: " + ru("ни с кем, ни о чём, ни у кого, ни в какой") + ".</p>"
      + "<p class=\"sum\">" + ru("нигде") + " answers " + ru("где?") + "; " + ru("никуда") + " answers " + ru("куда?") + " (motion). " + ru("никогда") + " = never.</p>"
      + "<p class=\"sum\">" + ru("никакой") + " agrees like " + ru("какой") + "; after " + ru("не") + " / " + ru("нет") + " use the genitive: " + ru("никаких машин, никакой машины") + ".</p>"
      + "<p class=\"sum\">Short answers drop " + ru("не") + ": " + ru("Никуда. Ни с кем. Ни о чём особенном. Ни в какой. Ни одного / Ни одной.") + "</p>"
      + "<p class=\"sum\">German hooks: <i>niemand, nichts, nie, nirgends, nirgendwohin, kein</i> — each plus " + ru("не") + " in Russian; <i>mit niemandem</i> → " + ru("ни с кем") + ".</p>"})

    def it(part, sub, k, s, w, ans, d, ex, tr, gl=None, **extra):
        item = {"part": part, "sub": sub, "k": k, "w": w, "s": s, "base": extra.pop("base", w), "a": ans, "d": d,
                "ex": ex, "translation": tr, "glosses": gl or []}
        item.update(extra)
        return item

    PA = "A · никто, ничто + не: pick the case"
    PB = "B · ни с кем; никогда, нигде, никуда"
    PC = "C · никакой, ни одного and short answers"
    EX = [
     # A · 14
     it("A", PA, "neg_decl", "Я ___ не звонил.", "никто", "никому",
        ["никого", "ничему", "кому-нибудь"],
        "звонить кому? takes the dative (indirect object): никому. The verb keeps не. (Steps 1 and 2)",
        "I didn’t call anybody."),
     it("A", PA, "neg_decl", "Я ___ не видел в клубе.", "никто", "никого",
        ["никому", "ничего", "кого-нибудь"],
        "видеть кого? — animate direct object, so the accusative = genitive form никого. Never *не видел кого-нибудь. (Steps 1 and 2)",
        "I didn’t see anybody at the club.", ["клуб: club"]),
     it("A", PA, "neg_decl", "Я ___ не знаю об этом.", "ничто", "ничего",
        ["ничто", "ничему", "что-нибудь"],
        "“Nothing” as a direct object after не is the genitive ничего, not ничто. (Step 2)",
        "I don’t know anything about it."),
     it("A", PA, "neg", "___ мне не звонил вчера.", "никто", "Никто",
        ["Никого", "Никому", "Кто-нибудь"],
        "никто is the subject, so it stays nominative; the verb is masculine singular and still has не. German: Niemand hat mich angerufen. (Step 1)",
        "Nobody called me yesterday."),
     it("A", PA, "neg_decl", "Я ___ не дарил подарки в этом году.", "никто", "никому",
        ["никого", "никем", "кому-то"],
        "дарить кому? что? — the person receiving is the indirect object (dative): никому. (Step 2)",
        "I didn’t give anybody presents this year.", ["дарить: to give (as a gift)"]),
     it("A", PA, "neg_trap", "Я ничего ___ понимаю в этом коде.", "не", "не",
        ["ни", "нет", "и"],
        "The double negative: ничего needs не on the verb. ни is only the prefix (or ни … ни …), never the verb’s negation. (Steps 1 and 7)",
        "I don’t understand anything in this code."),
     it("A", PA, "neg_trap", "Никто из гостей не ___ вовремя.", "прийти", "пришёл",
        ["пришли", "пришла", "пришло"],
        "никто as the subject takes a masculine singular verb, even for a group: Никто не пришёл. (Step 1)",
        "None of the guests came on time.", ["вовремя: on time"]),
     it("A", PA, "neg_decl", "Сегодня ___ не случилось.", "ничто", "ничего",
        ["ничему", "ничем", "что-нибудь"],
        "Everyday Russian says Ничего не случилось (genitive of negation), even though “nothing” is the subject. ничто as a subject is bookish. (Step 2)",
        "Nothing happened today."),
     it("A", PA, "neg_decl", "Он ___ не интересуется, кроме футбола.", "ничто", "ничем",
        ["ничего", "ничему", "чем-то"],
        "интересоваться чем? takes the instrumental: ничем. (Step 2)",
        "He isn’t interested in anything except football."),
     it("A", PA, "neg_decl", "Я ___ не боюсь.", "ничто", "ничего",
        ["ничему", "ничем", "ничто"],
        "бояться чего? takes the genitive: ничего. German: Ich habe vor nichts Angst. (Step 2)",
        "I’m not afraid of anything."),
     it("A", PA, "neg_decl", "Мы ___ не помогали вчера, у нас было собрание.", "никто", "никому",
        ["никого", "никем", "кому-нибудь"],
        "помогать кому? takes the dative: никому. (Step 2)",
        "We didn’t help anybody yesterday; we had a meeting.", ["собрание: meeting"]),
     it("A", PA, "neg_decl", "Она ___ не довольна.", "ничто", "ничем",
        ["ничего", "ничему", "ни о чём"],
        "довольна чем? takes the instrumental: ничем. She is never satisfied with anything. (Step 2)",
        "She isn’t happy with anything.", ["довольна: satisfied, pleased (fem.)"]),
     it("A", PA, "neg_decl", "Я там ___ не знаю.", "никто", "никого",
        ["никому", "никем", "кого-нибудь"],
        "знать кого? — animate direct object: никого. (Step 2)",
        "I don’t know anybody there."),
     it("A", PA, "neg", "В деревне ___ не говорит по-английски.", "никто", "никто",
        ["никого", "никому", "кто-нибудь"],
        "Subject → nominative никто, masculine singular verb, plus не. (Steps 1 and 2)",
        "Nobody in the village speaks English.", ["деревня: village"]),
     # B · 13
     it("B", PB, "neg_prep", "Мы ___ не говорили на встрече.", "ничто", "ни о чём",
        ["о ничём", "ни о ком", "ни с чем"],
        "говорить о чём? — the preposition о splits the word: ни о чём, never *о ничём. (Step 3)",
        "We didn’t talk about anything at the meeting.", ["встреча: meeting"]),
     it("B", PB, "neg_prep", "Мы ___ не виделись вчера.", "никто", "ни с кем",
        ["с никем", "никого", "ни с чем"],
        "видеться с кем? — с + instrumental, split by ни: ни с кем. Never *с никем. (Step 3)",
        "We didn’t see anybody yesterday."),
     it("B", PB, "neg_prep", "Я ___ не был в гостях на этой неделе.", "никто", "ни у кого",
        ["у никого", "никого", "ни к кому"],
        "быть в гостях у кого? — у + genitive, split: ни у кого. (Step 3)",
        "I didn’t visit anybody this week.", ["в гостях: visiting, as a guest"]),
     it("B", PB, "neg_prep", "Я ___ не согласен.", "никто", "ни с кем",
        ["с никем", "никому", "ни о ком"],
        "согласен с кем? — с + instrumental: ни с кем. (Step 3)",
        "I don’t agree with anybody."),
     it("B", PB, "neg_adv", "Мы ___ сегодня не ходили.", "никуда", "никуда",
        ["нигде", "ниоткуда", "куда-нибудь"],
        "ходить answers куда? (direction), so никуда. German: nirgendwohin. (Step 4)",
        "We didn’t go anywhere today."),
     it("B", PB, "neg_adv", "___ не было больших зданий.", "нигде", "Нигде",
        ["Никуда", "Ничего", "Где-нибудь"],
        "не было answers где? (location): нигде. After не было the noun is genitive: больших зданий. (Step 4)",
        "There were no big buildings anywhere."),
     it("B", PB, "neg_adv", "___ не покупайте там продукты!", "никогда", "Никогда",
        ["Нигде", "Никуда", "Когда-нибудь"],
        "“Never” = никогда; it works with the imperative too, still with не. (Step 4)",
        "Never buy groceries there!", ["продукты: groceries"]),
     it("B", PB, "neg_adv", "Он не был ___ в России.", "нигде", "нигде",
        ["никуда", "ниоткуда", "где-нибудь"],
        "быть answers где?, so нигде. Он нигде не был and Он не был нигде are both fine. (Step 4)",
        "He hasn’t been anywhere in Russia."),
     it("B", PB, "neg_adv", "Летом я ___ не езжу, у меня ферма.", "никуда", "никуда",
        ["нигде", "ниоткуда", "куда-то"],
        "ездить answers куда? → никуда. (Step 4)",
        "In summer I don’t go anywhere; I have a farm."),
     it("B", PB, "neg_adv", "— Где ты был вчера? — ___. Я весь день был дома.", "нигде", "Нигде",
        ["Никуда", "Ниоткуда", "Где-то"],
        "The question is где?, so the answer is нигде. No verb in the answer, so no не. (Steps 4 and 6)",
        "“Where were you yesterday?” “Nowhere. I was home all day.”"),
     it("B", PB, "neg_adv", "Я ___ не был в Москве, но очень хочу поехать.", "никогда", "никогда",
        ["нигде", "никуда", "когда-нибудь"],
        "“Never” = никогда + не. (Step 4)",
        "I’ve never been to Moscow, but I really want to go."),
     it("B", PB, "neg_decl", "Я ___ не звоню после десяти вечера.", "никто", "никому",
        ["никого", "никем", "ни о ком"],
        "звонить кому? → dative никому. (Step 2)",
        "I don’t call anybody after ten at night."),
     it("B", PB, "neg_adv", "Она ___ не спешит.", "никуда", "никуда",
        ["нигде", "никого", "куда-нибудь"],
        "спешить answers куда? (hurrying somewhere) → никуда. (Step 4)",
        "She isn’t in a hurry (to go anywhere)."),
     # C · 13
     it("C", PC, "neg_adj", "Я не встретил ___ друзей в клубе.", "никакой", "никаких",
        ["никакие", "никакими", "никаким"],
        "After не + verb the object goes into the genitive: никаких друзей (genitive plural). (Step 5)",
        "I didn’t meet any friends at the club."),
     it("C", PC, "neg_adj", "Я ___ студентов там не видел.", "никакой", "никаких",
        ["никакие", "никакого", "каких-нибудь"],
        "Genitive of negation, plural: никаких студентов. Word order is free; не stays before the verb. (Step 5)",
        "I didn’t see any students there."),
     it("C", PC, "neg_adj", "Мы не будем говорить ___ проблемах.", "никакой", "ни о каких",
        ["о никаких", "ни о какие", "ни о каком"],
        "говорить о чём? — о + prepositional plural, split by ни: ни о каких проблемах. (Steps 3 and 5)",
        "We won’t talk about any problems."),
     it("C", PC, "neg_adj", "___ политики не изменят наше мнение.", "никакой", "Никакие",
        ["Никаких", "Никаким", "Какие-нибудь"],
        "политики is the subject, so никакие is nominative plural. (Step 5)",
        "No politicians will change our opinion.", ["мнение: opinion"]),
     it("C", PC, "neg_adj", "Там нет ___ ресторанов.", "никакой", "никаких",
        ["никакие", "никаким", "ни в каких"],
        "нет always takes the genitive: никаких ресторанов. (Step 5)",
        "There are no restaurants there at all."),
     it("C", PC, "neg_adj", "Он не купил ___ машины.", "никакой", "никакой",
        ["никакая", "никаким", "никакого"],
        "Textbook genitive after не: никакой машины (feminine genitive). In speech you also hear не купил никакую машину. (Step 5)",
        "He didn’t buy any car.", alt=["никакую"]),
     it("C", PC, "neg_short", "— В какой ресторан вы собираетесь пойти? — ___.", "никакой", "Ни в какой",
        ["В никакой", "Никакой", "Ни в каком"],
        "The answer keeps the question’s preposition and case (в + accusative), split by ни: Ни в какой. (Steps 3 and 6)",
        "“Which restaurant are you planning to go to?” “None.”"),
     it("C", PC, "neg_short", "— Куда вы ездили? — ___.", "никуда", "Никуда",
        ["Нигде", "Ни куда", "Куда-то"],
        "куда? → никуда, written as one word. (Steps 4 and 6)",
        "“Where did you go?” “Nowhere.”"),
     it("C", PC, "neg_short", "— С кем вы встречались сегодня? — ___.", "никто", "Ни с кем",
        ["С никем", "Никем", "Никого"],
        "с кем? → Ни с кем: preposition in the middle. (Steps 3 and 6)",
        "“Who did you meet with today?” “Nobody.”"),
     it("C", PC, "neg_short", "— О чём вы говорили с друзьями? — Ни о чём ___.", "особенный", "особенном",
        ["особенное", "особенного", "особенным"],
        "ни о чём is prepositional, so the adjective is prepositional too: ни о чём особенном. Compare Ничего особенного (genitive). (Step 6)",
        "“What did you talk about with your friends?” “Nothing special.”"),
     it("C", PC, "neg_short", "— Сколько у вас собак? — ___.", "ни один", "Ни одной",
        ["Ни одного", "Ни один", "Ни одна"],
        "собака is feminine, so “not a single one” = ни одной (genitive). Natives prefer this to Ноль. (Step 6)",
        "“How many dogs do you have?” “Not a single one.”"),
     it("C", PC, "neg_short", "— Сколько у вас поросят? — ___. Может быть, купим весной.", "ни один", "Ни одного",
        ["Ни одной", "Ни один", "Ни одним"],
        "поросёнок is masculine, so ни одного (genitive). (Step 6)",
        "“How many piglets do you have?” “Not a single one. Maybe we’ll buy some in the spring.”", ["поросята: piglets"]),
     it("C", PC, "neg_short", "— Что ты купил на рынке? — ___, всё было дорого.", "ничто", "Ничего",
        ["Ничто", "Ничем", "Что-нибудь"],
        "купить что? — “nothing” as an object is ничего. (Steps 2 and 6)",
        "“What did you buy at the market?” “Nothing; everything was expensive.”"),
    ]
    assert len(EX) == 40, len(EX)
    ss = [e["s"] for e in EX]
    assert len(ss) == len(set(ss)), [s for s in ss if ss.count(s) > 1]
    for e in EX:
        assert e["a"] not in e["d"], e
        assert len(e["d"]) == 3, e
        assert "Step" in e["ex"], e["s"]

    return {
      "id": "LN",
      "title": "Negative pronouns: никто, ничто, никогда, никуда, нигде, никакой",
      "goal": "By the end you'll use the double negative (ни- word + не), decline никто / ничто / никакой, split a preposition (ни с кем, ни о чём), choose нигде (где?) or никуда (куда?), and give short answers: Я никого не видел. Мы ни о чём не говорили. Куда вы ездили? — Никуда. Сколько у вас собак? — Ни одной.",
      "minutes": "20–25 min to read, then %d exercises" % len(EX),
      "sections": S,
      "parts": {"A": PA, "B": PB, "C": PC},
      "practice": {
        "title": "Now use it: write to your tutor",
        "text": "Answer in chat: What did you NOT do this week? Write 6 sentences: one with никто as the subject, one with никого or никому, one with ничего, one with a split preposition (ни с кем, ни о чём, ни у кого), one with нигде or никуда (check: где or куда?), and one with никаких + genitive plural. Then answer two questions in one word: Куда вы ездили? Сколько у вас коз?",
        "examples": ["Никто мне не звонил в понедельник.", "Я никому не писал.", "Я ничего не купил.", "Я ни с кем не встречался.", "Мы никуда не ездили.", "На ферме нет никаких коз. — Ни одной!"]
      },
      "exercises": EX,
    }
