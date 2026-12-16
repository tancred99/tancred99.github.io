# Lesson LI: indefinite pronouns and adverbs with -то, -нибудь, -либо and кое-.
# Full family, decision guide, declension, mid-preposition кое-, exceptions.
# Imported by lessons_src.py. Placed after LK, before the L10 placeholder.
# L10–L12 stay reserved and are not renumbered.

def build(t, ru, exl):
    def rv(inner, hint="Say each word out loud first. Then check the stress:"):
        return ('<div class="rv nostress"><div class="rvbar"><span class="rvh">%s</span>'
                '<button type="button" class="sbtn" data-rv="1" aria-pressed="false">Show stress ´</button></div>%s</div>') % (hint, inner)

    S = []

    S.append({"h": "Step 1 · Someone, anyone, I won’t say who", "open": True, "html":
      "<p>Russian builds its <b>indefinite pronouns</b> and <b>indefinite adverbs</b> (" + ru("неопределённые местоимения") + " and " + ru("неопределённые наречия") + ") by taking a question word — " + ru("кто, что, где, куда, когда…") + " — and adding a suffix: " + ru("-то") + ", " + ru("-нибудь") + ", " + ru("-либо") + ", or the prefix " + ru("кое-") + ".</p>"
      + t(["Suffix", "Meaning", "Typical use", "Example"], [
        [ru("-то"), "a <b>specific</b> person, thing, place or time, but the speaker does not know (or has forgotten) which", "statements about a real event, especially in the past or present", ru("Кто-то звонит.") + " Somebody is ringing (a real person, identity unknown)."],
        [ru("-нибудь"), "<b>any</b> person, thing, place or time — unspecified, not picked out", "questions, imperatives, " + ru("давай") + ", " + ru("хочу") + ", conditions (" + ru("если") + "), the future when nothing is fixed yet", ru("Купи что-нибудь к чаю.") + " Buy something (anything suitable) to go with the tea."],
        [ru("кое-"), "the speaker <b>knows</b> who, what or where, but <b>will not say</b>", "hints, understatement, “a certain…”", ru("Я купил кое-что.") + " I bought a certain something (I know what; I’m not telling)."],
        [ru("-либо"), "same idea as " + ru("-нибудь") + ", but more formal or written", "official style, careful speech; you can usually treat it as a formal twin of " + ru("-нибудь"), ru("кто-либо") + " = formal " + ru("кто-нибудь")],
      ])
      + "<p>These are not the same as the negative series " + ru("никто, ничто, никогда, нигде") + ". After " + ru("не") + " you need the negative word, not an indefinite: " + ru("Никто не звонил") + " — nobody rang. Never " + ru("*не кто-нибудь") + ". The whole " + ru("ни-") + " series (double negative, declension, никуда vs нигде, никакой) has its own lesson right after this one: " + '<button type="button" class="xlink" data-lopen="LN" style="background:none;border:0;padding:0;font:inherit;color:inherit;text-decoration:underline;cursor:pointer">Negative pronouns</button>' + ".</p>"
      + exl([("Кто-то оставил тебе записку.", "Somebody left you a note. (a specific person, identity unknown)"),
             ("Тебе кто-нибудь звонил?", "Did anybody ring you? (we don’t even know whether anyone did)"),
             ("Я купил кое-что к ужину.", "I bought a certain something for dinner. (I know what; I’m not saying)"),
             ("Никто не звонил вечером.", "Nobody rang in the evening.")])
      + '<p class="tip"><b>German hook.</b> ' + ru("-то") + " is closest to <i>jemand / etwas / irgendwo</i> used of a concrete but unidentified thing: <i>jemand hat angerufen, ich habe etwas gehört</i>. " + ru("-нибудь") + " is closer to <i>irgendjemand / irgendetwas / irgendwo / irgendwann</i> in questions and offers: <i>hat irgendjemand angerufen? kauf irgendwas zum Tee</i>. " + ru("кое-") + " has no one-word German match — it is “a certain person / thing I know but won’t name” (a bit like <i>jemand Bestimmtes</i> or <i>gewisses etwas</i>).</p>"})

    S.append({"h": "Step 2 · The full family", "open": False, "html":
      "<p>The same four markers attach to the whole question-word family. Learn the row, then the choice of column becomes the only decision.</p>"
      + rv(t(["Question word", ru("-то"), ru("-нибудь"), ru("-либо") + " (formal)", ru("кое-")], [
        [ru("кто") + " (who)", ru("кто-то"), ru("кто-нибудь"), ru("кто-либо"), ru("кое-кто")],
        [ru("что") + " (what)", ru("что-то"), ru("что-нибудь"), ru("что-либо"), ru("кое-что")],
        [ru("где") + " (where, location)", ru("где-то"), ru("где-нибудь"), ru("где-либо"), ru("кое-где")],
        [ru("куда") + " (where to)", ru("куда-то"), ru("куда-нибудь"), ru("куда-либо"), ru("кое-куда")],
        [ru("откуда") + " (where from)", ru("откуда-то"), ru("откуда-нибудь"), ru("откуда-либо"), ru("кое-откуда")],
        [ru("когда") + " (when)", ru("когда-то"), ru("когда-нибудь"), ru("когда-либо"), ru("кое-когда")],
        [ru("как") + " (how)", ru("как-то"), ru("как-нибудь"), ru("как-либо"), ru("кое-как") + " †"],
        [ru("какой") + " (what kind / which)", ru("какой-то"), ru("какой-нибудь"), ru("какой-либо"), ru("кое-какой")],
        [ru("чей") + " (whose)", ru("чей-то"), ru("чей-нибудь"), ru("чей-либо"), ru("кое-чей") + " (rare)"],
        [ru("почему") + " (why)", ru("почему-то"), "rare", "—", "—"],
        [ru("зачем") + " (what for)", ru("зачем-то"), "rare", "—", "—"],
        [ru("сколько") + " (how many)", ru("сколько-то"), ru("сколько-нибудь"), ru("сколько-либо"), "—"],
      ]))
      + "<p>† " + ru("кое-как") + " does <b>not</b> mean “in a certain way I won’t describe.” It is an idiom: <b>sloppily, in a slapdash way</b>. See the exceptions box in Step 8.</p>"
      + "<p>" + ru("почему-то") + " (“for some reason”) is very common; " + ru("почему-нибудь") + " is rare. The same is true of " + ru("зачем-то") + ". For “whose,” " + ru("чей-то") + " is the everyday form; " + ru("чей-нибудь") + " is less frequent than " + ru("чей-либо") + " in careful style, but all three exist.</p>"
      + '<p class="tip"><b>Hyphen.</b> The suffix is always written with a hyphen: ' + ru("кто-то") + ", " + ru("что-нибудь") + ", " + ru("какой-либо") + ". " + ru("кое-") + " is also hyphenated (" + ru("кое-кто") + ", " + ru("кое-что") + "), except when a preposition splits it — Step 7.</p>"})

    S.append({"h": "Step 3 · The decision guide: -то or -нибудь?", "open": False, "html":
      "<p>This is the core of the lesson. The question word gives you the row; this guide gives you the column.</p>"
      + t(["Choose", "When", "Examples"], [
        [ru("-то"), "You are <b>stating</b> that a real, specific event happened (or is happening), but you do not know — or have forgotten — the exact person, thing, place or time.",
         ru("Кто-то звонит.") + " · " + ru("Я что-то слышал.") + " · " + ru("Мы едем куда-то, но я не знаю куда.") + " · " + ru("Я когда-то был в Париже.")],
        [ru("-нибудь"), "Nothing has been picked out yet. Typical frames: <b>questions</b>, <b>imperatives</b>, " + ru("давай / давайте") + ", " + ru("хочу") + ", " + ru("если") + " (conditions), and an open <b>future</b>.",
         ru("Тебе кто-нибудь звонил?") + " · " + ru("Купи что-нибудь.") + " · " + ru("Давай куда-нибудь пойдём.") + " · " + ru("Я хочу куда-нибудь поехать.") + " · " + ru("Если кто-нибудь позвонит…") + " · " + ru("Ты когда-нибудь был в России?")],
      ])
      + "<p>A compact pair to memorise:</p>"
      + exl([("Мне кто-нибудь звонил вечером?", "Did anybody ring me in the evening? (we don’t know whether anyone did)"),
             ("Да, кто-то звонил, но он не представился.", "Yes, somebody rang, but he didn’t introduce himself. (a specific person, still unnamed)"),
             ("Ты когда-нибудь был в России?", "Have you ever been to Russia?"),
             ("Я когда-то был в Париже.", "I was in Paris once / at some point (in the past)."),
             ("Давай что-нибудь купим к чаю.", "Let’s buy something to go with the tea."),
             ("Я что-то услышал, но не помню что.", "I heard something, but I don’t remember what.")])
      + '<p class="tip"><b>Quick test.</b> If you could add “a particular one, I just don’t know which,” use ' + ru("-то") + '. If you could add “any one will do / did anyone at all?,” use ' + ru("-нибудь") + '. German: <i>jemand hat angerufen</i> → ' + ru("кто-то звонил") + '; <i>hat irgendjemand angerufen?</i> → ' + ru("кто-нибудь звонил?") + '.</p>'
      + "<p>" + ru("когда-то") + " in a statement often simply means <b>once, formerly, at some past time</b>, not “at an unknown clock time.” " + ru("когда-нибудь") + " in a question is the usual way to say <b>ever</b>.</p>"})

    S.append({"h": "Step 4 · Как склоняется кто-то и что-то", "open": False, "html":
      "<p>" + ru("кто-то / кто-нибудь / кто-либо") + " decline like " + ru("кто") + "; " + ru("что-то / что-нибудь / что-либо") + " decline like " + ru("что") + ". The suffix stays at the end and never changes. A preposition stays in front.</p>"
      + rv(t(["Case " + ru("(падеж)"), ru("кто-то"), ru("кто-нибудь"), ru("что-то"), ru("что-нибудь")], [
        ["nominative " + ru("(именительный)"), ru("кто-то"), ru("кто-нибудь"), ru("что-то"), ru("что-нибудь")],
        ["genitive " + ru("(родительный)"), ru("кого-то"), ru("кого-нибудь"), ru("чего-то"), ru("чего-нибудь")],
        ["dative " + ru("(дательный)"), ru("кому-то"), ru("кому-нибудь"), ru("чему-то"), ru("чему-нибудь")],
        ["accusative " + ru("(винительный)"), ru("кого-то"), ru("кого-нибудь"), ru("что-то"), ru("что-нибудь")],
        ["instrumental " + ru("(творительный)"), ru("кем-то"), ru("кем-нибудь"), ru("чем-то"), ru("чем-нибудь")],
        ["prepositional " + ru("(предложный)"), ru("о ком-то"), ru("о ком-нибудь"), ru("о чём-то"), ru("о чём-нибудь")],
      ]))
      + exl([("Ты кого-нибудь видел сегодня?", "Did you see anybody today? (видеть кого?)"),
             ("Я кого-то видел у церкви.", "I saw somebody by the church."),
             ("Он разговаривает с кем-то.", "He is talking with somebody. (с + instrumental)"),
             ("Ты уже с кем-нибудь познакомился в Москве?", "Have you already met anybody in Moscow?"),
             ("Расскажи мне о чём-нибудь хорошем.", "Tell me about something nice. (о + prepositional)")])
      + '<p class="tip"><b>Remember the ё.</b> The prepositional of ' + ru("что") + " is " + ru("о чём") + ", so: " + ru("о чём-то") + ", " + ru("о чём-нибудь") + ". The instrumental is " + ru("чем-то / чем-нибудь") + " (no ё). Same split you know from " + ru("о чём?") + " vs " + ru("с чем?") + ".</p>"})

    S.append({"h": "Step 5 · какой-то, какой-нибудь and чей-то", "open": False, "html":
      "<p>" + ru("какой-то") + " and " + ru("какой-нибудь") + " are <b>indefinite adjectives</b>: they agree with the noun in gender, number and case, exactly like " + ru("какой") + ". Put the suffix on after you have declined " + ru("какой") + ".</p>"
      + rv(t(["", "Masc.", "Neut.", "Fem.", "Plural"], [
        ["nominative", ru("какой-то"), ru("какое-то"), ru("какая-то"), ru("какие-то")],
        ["genitive", ru("какого-то"), ru("какого-то"), ru("какой-то"), ru("каких-то")],
        ["dative", ru("какому-то"), ru("какому-то"), ru("какой-то"), ru("каким-то")],
        ["accusative (things)", ru("какой-то"), ru("какое-то"), ru("какую-то"), ru("какие-то")],
        ["accusative (people, animals)", ru("какого-то"), ru("какое-то"), ru("какую-то"), ru("каких-то")],
        ["instrumental", ru("каким-то"), ru("каким-то"), ru("какой-то"), ru("какими-то")],
        ["prepositional", ru("каком-то"), ru("каком-то"), ru("какой-то"), ru("каких-то")],
      ]))
      + "<p>The " + ru("-нибудь") + " column is the same endings plus " + ru("-нибудь") + ": " + ru("какую-нибудь книгу") + ", " + ru("каким-нибудь человеком") + ", " + ru("о каких-нибудь реформах") + ". The decision guide is unchanged: a specific unidentified book is " + ru("какую-то книгу") + "; “any book will do” is " + ru("какую-нибудь книгу") + ".</p>"
      + exl([("Тебе звонила какая-то женщина.", "Some (unidentified) woman rang you."),
             ("Он оставил какую-то книгу.", "He left some book (a particular one, I don’t know which)."),
             ("Давай посмотрим какой-нибудь фильм.", "Let’s watch some film (any film)."),
             ("Давай поедем в какую-нибудь страну.", "Let’s go to some country."),
             ("Говорили о каких-то реформах.", "They talked about some reforms.")])
      + "<p>" + ru("чей-то") + " (“somebody’s”) declines like " + ru("чей") + " / " + ru("мой") + ":</p>"
      + t(["Case", "Masc.", "Neut.", "Fem.", "Plural"], [
        ["nominative", ru("чей-то"), ru("чьё-то"), ru("чья-то"), ru("чьи-то")],
        ["genitive", ru("чьего-то"), ru("чьего-то"), ru("чьей-то"), ru("чьих-то")],
        ["dative", ru("чьему-то"), ru("чьему-то"), ru("чьей-то"), ru("чьим-то")],
        ["accusative (things / people)", ru("чей-то") + " / " + ru("чьего-то"), ru("чьё-то"), ru("чью-то"), ru("чьи-то") + " / " + ru("чьих-то")],
        ["instrumental", ru("чьим-то"), ru("чьим-то"), ru("чьей-то"), ru("чьими-то")],
        ["prepositional", ru("чьём-то"), ru("чьём-то"), ru("чьей-то"), ru("чьих-то")],
      ])
      + exl([("Пальто лежит под чьим-то плащом.", "The coat is lying under somebody’s raincoat. (под + instrumental)")])})

    S.append({"h": "Step 6 · The adverb series", "open": False, "html":
      "<p>The place, time and manner words do not decline. The only choices are the column (" + ru("-то / -нибудь / кое-") + ") and the right question word.</p>"
      + t(["Ask", "Pick this row", "Don’t confuse with"], [
        [ru("где?") + " (location: where is it?)", ru("где-то / где-нибудь / кое-где"), ru("куда-то") + " is motion towards"],
        [ru("куда?") + " (direction: where to?)", ru("куда-то / куда-нибудь / кое-куда"), ru("где-то") + " is a location, not a destination"],
        [ru("откуда?") + " (source: where from?)", ru("откуда-то / откуда-нибудь / кое-откуда"), ""],
        [ru("когда?") + " (time)", ru("когда-то / когда-нибудь / кое-когда"), ru("когда-то") + " often = “once, formerly”"],
        [ru("как?") + " (manner)", ru("как-то / как-нибудь") + "; see exceptions for " + ru("кое-как") + " and " + ru("как-то раз"), ""],
        [ru("почему?") + " (reason)", ru("почему-то") + " is the everyday form (“for some reason”)", ru("почему-нибудь") + " is rare"],
      ])
      + exl([("Мой телефон лежит где-то в комнате.", "My phone is lying somewhere in the room. (где?, a specific unknown place)"),
             ("Ты куда-нибудь ездил в Беларуси?", "Did you go anywhere in Belarus? (куда? — a verb of motion)"),
             ("Давай куда-нибудь пойдём после работы.", "Let’s go somewhere after work."),
             ("Мы едем куда-то, но я не знаю куда.", "We’re going somewhere, but I don’t know where."),
             ("Он почему-то молчит.", "For some reason he is silent."),
             ("Я когда-то был в Париже.", "I was in Paris once.")])
      + '<p class="tip"><b>German:</b> <i>irgendwo</i> (location) vs <i>irgendwohin</i> (direction) vs <i>irgendwoher</i> (source) is the same three-way split as ' + ru("где-то / куда-то / откуда-то") + ". <i>irgendwann</i> in a question is " + ru("когда-нибудь") + "; “once, formerly” is " + ru("когда-то") + ".</p>"})

    S.append({"h": "Step 7 · кое-: I know, but I won’t say", "open": False, "html":
      "<p>" + ru("кое-кто, кое-что, кое-где, кое-куда") + " mean “a certain person / thing / place — I know which, I’m not telling.” That is a different meaning from both " + ru("-то") + " and " + ru("-нибудь") + ".</p>"
      + exl([("Я купил кое-что к ужину.", "I bought a certain something for dinner. (I know what.)"),
             ("Мы ездили кое-куда на выходные.", "We went to a certain place for the weekend. (I know where; I’m not saying.)"),
             ("Кое-кто из коллег уже знает.", "A certain someone among the colleagues already knows.")])
      + "<p><b>The mid-preposition rule.</b> When " + ru("кое-") + " meets a preposition, the preposition <b>splits</b> the word and sits in the middle: " + ru("кое с кем") + ", " + ru("кое о чём") + ", " + ru("кое у кого") + ", " + ru("кое к кому") + ". Do not write " + ru("*с кое-кем") + " or " + ru("*у кое-кого") + ".</p>"
      + rv(t(["Without a preposition", "With a preposition (split)"], [
        [ru("кое-кто"), ru("кое у кого") + ", " + ru("кое с кем") + ", " + ru("кое к кому") + ", " + ru("кое о ком")],
        [ru("кое-что"), ru("кое о чём") + ", " + ru("кое с чем") + ", " + ru("кое в чём")],
        [ru("кое-где"), "usually no preposition (already an adverb)"],
        [ru("кое-какой"), ru("кое с каким") + ", " + ru("кое в каком") + " (rare in everyday speech)"],
      ]))
      + exl([("Он разговаривает кое с кем из офиса.", "He is talking with a certain person from the office. (I know who.)"),
             ("Я взял деньги кое у кого.", "I borrowed money from a certain person. (not *у кое-кого)"),
             ("Мы говорили кое о чём важном.", "We talked about a certain important thing.")])
      + "<p>" + ru("-либо") + " is the formal twin of " + ru("-нибудь") + ": " + ru("кто-либо, что-либо, какой-либо, когда-либо") + ". In this course you can read it and treat it as " + ru("-нибудь") + " in a more official register. It declines the same way: " + ru("кого-либо, чем-либо, о чём-либо") + ".</p>"})

    S.append({"h": "Step 8 · Exceptions and traps", "open": False, "html":
      "<p>A short box to check before you lock in a form.</p>"
      + rv(t(["Trap", "Right form", "Why"], [
        [ru("*не кто-нибудь / *не что-то") + " after a negation", ru("Никто не звонил.") + " · " + ru("Я ничего не слышал.") + " · " + ru("Я никогда не был в Париже."),
         "Negation takes the " + ru("ни-") + " series (full lesson: " + '<button type="button" class="xlink" data-lopen="LN" style="background:none;border:0;padding:0;font:inherit;color:inherit;text-decoration:underline;cursor:pointer">Negative pronouns</button>' + "; " + ru("никто, ничто, никогда, нигде, никакой") + "), usually with a genitive after " + ru("не") + " for " + ru("ничто") + " → " + ru("ничего") + ". Do not combine " + ru("не") + " with " + ru("-то / -нибудь") + "."],
        [ru("кое-как") + " ≠ “in a certain way”", ru("Он сделал работу кое-как."),
         "Idiom: <b>sloppily, in a slapdash way</b>. The “I know but won’t say” meaning of " + ru("кое-") + " is lost here."],
        [ru("как-то") + " can mean “once / one time”", ru("Как-то раз мы ездили в Брест.") + " · " + ru("Я как-то был в театре."),
         ru("как-то") + " is also “somehow.” " + ru("Как-то раз") + " is a set phrase for “once, one day.” " + ru("как-нибудь") + " is “somehow / sometime (any old way, or at some later point).”"],
        [ru("когда-то") + " is often just “once, formerly”", ru("Я когда-то был в Париже."),
         "Not “at an unknown hour.” " + ru("когда-нибудь") + " in a question is “ever.”"],
        [ru("почему-то") + " is the everyday “for some reason”", ru("Он почему-то молчит."),
         ru("почему-нибудь") + " and " + ru("зачем-нибудь") + " are rare. Prefer " + ru("почему-то") + " / " + ru("зачем-то") + "."],
        ["Writing " + ru("*с кое-кем") + ", " + ru("*у кое-кого"), ru("кое с кем") + ", " + ru("кое у кого") + ", " + ru("кое о чём"),
         "The preposition splits " + ru("кое-") + " and the pronoun. The pronoun still declines."],
        ["The " + ru("ни-") + " series splits the same way", ru("О чём ты думаешь? — Ни о чём.") + " · " + ru("Я ни с кем не говорил.") + " · " + ru("ни у кого"),
         "Just like " + ru("кое-") + ", a preposition sits <b>in the middle</b> of a " + ru("ни-") + " pronoun: " + ru("ни о чём, ни с кем, ни у кого, ни о ком") + ". Not *" + ru("о ничём") + " or *" + ru("с никем") + ". When there is a verb, " + ru("не") + " still goes before it. More in " + '<button type="button" class="xlink" data-lopen="LN" style="background:none;border:0;padding:0;font:inherit;color:inherit;text-decoration:underline;cursor:pointer">Negative pronouns</button>' + ", Step 3."],
        [ru("где-то") + " vs " + ru("куда-то"), ru("лежит где-то") + " · " + ru("едем куда-то"),
         ru("где") + " is location; " + ru("куда") + " is destination; " + ru("откуда") + " is source. The verb tells you which row to use."],
      ]))
      + '<p class="tip"><b>German reminders.</b> <i>niemand hat angerufen</i> = ' + ru("никто не звонил") + ', never *nicht irgendjemand. <i>irgendwo / irgendwohin / irgendwoher</i> = ' + ru("где-то / куда-то / откуда-то") + '. There is no German shortcut for the mid-preposition split of ' + ru("кое-") + ': you just have to write ' + ru("кое с кем") + ', not *mit кое-кем.</p>'})

    S.append({"h": "Step 9 · Summary", "open": False, "html":
      "<p class=\"sum\">The family is " + ru("кто, что, где, куда, откуда, когда, как, какой, чей, почему, сколько, зачем") + " plus " + ru("-то, -нибудь, -либо") + " or " + ru("кое-") + ".</p>"
      + "<p class=\"sum\">" + ru("-то") + " = a specific but unknown person, thing, place or time (statements, especially past and present). " + ru("-нибудь") + " = any / unspecified (questions, imperatives, " + ru("давай") + ", " + ru("хочу") + ", " + ru("если") + ", open future). " + ru("кое-") + " = I know, but I won’t say. " + ru("-либо") + " is a formal " + ru("-нибудь") + ".</p>"
      + "<p class=\"sum\">Decline " + ru("кто- / что-") + " like " + ru("кто / что") + ", and " + ru("какой-то / чей-то") + " like " + ru("какой / чей") + ". The suffix stays at the end. Prepositions stay in front — except they <b>split</b> " + ru("кое-") + ": " + ru("кое с кем, кое о чём, кое у кого") + ".</p>"
      + "<p class=\"sum\">Watch the traps: " + ru("никто / ничего") + " after negation; " + ru("кое-как") + " = sloppily; " + ru("как-то раз") + " = once; " + ru("когда-то") + " = once, formerly; " + ru("почему-то") + " is the usual “for some reason”; " + ru("где / куда / откуда") + " are not interchangeable.</p>"
      + "<p class=\"sum\">German hooks: <i>jemand / etwas</i> ≈ " + ru("-то") + "; <i>irgendjemand / irgendetwas / irgendwo / irgendwann</i> ≈ " + ru("-нибудь") + "; <i>nirgendwohin</i> vs <i>irgendwo</i> = " + ru("куда") + " vs " + ru("где") + "; " + ru("кое-") + " has no single German word.</p>"})


    def it(part, sub, k, s, w, ans, d, ex, tr, gl=None, **extra):
        item = {"part": part, "sub": sub, "k": k, "w": w, "s": s, "base": extra.pop("base", w), "a": ans, "d": d,
                "ex": ex, "translation": tr, "glosses": gl or []}
        item.update(extra)
        return item

    PA = "A · -то or -нибудь? The decision"
    PB = "B · Endings: кто, что, какой, чей"
    PC = "C · Adverbs, кое-, and the traps"
    EX = [
     # A · 14, including worksheet Ex. 1
     it("A", PA, "indef", "Смотри! ___ оставил тебе записку. — Это, наверное, Маша.", "кто-то", "Кто-то",
        ["Кто-нибудь", "Кто-либо", "Кое-кто"],
        "A concrete event: there was a specific person, even if we don’t know who. German: jemand hat…, not irgendjemand. (Steps 1 and 3)",
        "Look! Someone left you a note. — That’s probably Masha."),
     it("A", PA, "indef", "Слышишь! ___ звонит. — Может быть, это мой коллега.", "кто-то", "Кто-то",
        ["Кто-нибудь", "Никто", "Кое-кто"],
        "A specific event happening now: a real person, just unidentified. кто́-то, not кто́-нибудь. (Steps 1 and 3)",
        "Listen! Someone is ringing. — Maybe it’s my colleague."),
     it("A", PA, "indef", "Я слышал ___, но не помню точно, что.", "что-то", "что-то",
        ["что-нибудь", "кое-что", "ничего"],
        "Past statement about a specific (if forgotten) thing. German: ich habe etwas gehört. (Steps 1 and 3)",
        "I heard something, but I don’t remember exactly what."),
     it("A", PA, "indef", "Купи ___ к чаю.", "что-нибудь", "что-нибудь",
        ["что-то", "кое-что", "ничего"],
        "An imperative: any suitable thing will do. German: kauf irgendetwas. Imperatives, suggestions and дава́й almost always take -нибудь. (Step 3)",
        "Buy something to go with the tea."),
     it("A", PA, "indef", "Мне ___ звонил вечером?", "кто-нибудь", "кто-нибудь",
        ["кто-то", "кое-кто", "никто"],
        "A yes/no question: we don’t know whether anyone rang at all. German: hat irgendjemand…? (Step 3)",
        "Did anybody ring me in the evening?"),
     it("A", PA, "indef", "Да, ___ звонил, но он не представился.", "кто-то", "кто-то",
        ["кто-нибудь", "кое-кто", "никто"],
        "Now it’s a past statement: a specific person did ring, we just don’t know who. The pair кто́-нибудь? / да, кто́-то is the classic contrast. (Step 3)",
        "Yes, somebody rang, but he didn’t introduce himself."),
     it("A", PA, "indef", "Ты ___ был в России?", "когда-нибудь", "когда-нибудь",
        ["когда-то", "кое-когда", "никогда"],
        "A question: “ever / at any time.” German: warst du irgendwann / jemals…? когда́-нибудь in questions ≈ “ever.” (Steps 3 and 6)",
        "Have you ever been to Russia?"),
     it("A", PA, "indef", "Я ___ был в Париже.", "когда-то", "когда-то",
        ["когда-нибудь", "кое-когда", "никогда"],
        "A past statement: a specific (if vague) time, often just “once, formerly.” German: ich war einmal / damals… (Steps 3, 6 and 8)",
        "I was in Paris once (at some point)."),
     it("A", PA, "indef", "Давай ___ купим к чаю.", "что-нибудь", "что-нибудь",
        ["что-то", "кое-что", "ничего"],
        "дава́й is a suggestion, so -нибудь. Same rule as the imperative. (Step 3)",
        "Let’s buy something to go with the tea."),
     it("A", PA, "indef", "Я хочу ___ поехать на выходные.", "куда-нибудь", "куда-нибудь",
        ["куда-то", "кое-куда", "никуда"],
        "хоте́ть + an unspecified destination → -нибудь. German: ich will irgendwohin fahren. (Steps 3 and 6)",
        "I want to go somewhere for the weekend."),
     it("A", PA, "indef", "Мы едем ___, но я не знаю куда.", "куда-то", "куда-то",
        ["куда-нибудь", "кое-куда", "никуда"],
        "A present statement about a specific trip whose destination is unknown to the speaker. куда́-то, not куда́-нибудь. (Steps 3 and 6)",
        "We’re going somewhere, but I don’t know where."),
     it("A", PA, "indef", "Давай ___ пойдём после работы.", "куда-нибудь", "куда-нибудь",
        ["куда-то", "кое-куда", "никуда"],
        "Suggestion: any place will do. дава́й + -нибудь. (Steps 3 and 6)",
        "Let’s go somewhere after work."),
     it("A", PA, "indef_decl", "Ты ___ видел сегодня на ферме?", "кто-нибудь", "кого-нибудь",
        ["кого-то", "кое-кого", "никого"],
        "Question + animate accusative of кто. ви́деть кого́? кто declines, the suffix -нибудь stays put. (Steps 3 and 4)",
        "Did you see anybody at the farm today?"),
     it("A", PA, "indef_decl", "Я ___ видел у церкви, но не знаю, кто это был.", "кто-то", "кого-то",
        ["кого-нибудь", "кое-кого", "никого"],
        "Past statement: a specific person was there. Accusative of кто-то is кого́-то. (Steps 3 and 4)",
        "I saw somebody by the church, but I don’t know who it was."),

     # B · 16, including worksheet Ex. 2
     it("B", PB, "indef", "Мне ___ звонил?", "кто-нибудь", "кто-нибудь",
        ["кто-то", "кое-кто", "никто"],
        "Existence question → -нибудь. Nominative: кто́ is the subject of звони́л. (Step 3)",
        "Did anybody ring me?"),
     it("B", PB, "indef_decl", "Да, тебе звонила ___ женщина.", "какой-то", "какая-то",
        ["какая-нибудь", "кое-какая", "никакая"],
        "A specific unidentified woman: какой-то agrees with же́нщина (feminine nominative) → кака́я-то. The suffix -то stays at the end. (Step 5)",
        "Yes, some woman rang you."),
     it("B", PB, "indef", "Он просил мне ___ передать?", "что-нибудь", "что-нибудь",
        ["что-то", "кое-что", "ничего"],
        "Question → -нибудь. переда́ть что? Accusative of что is still что. (Steps 3 and 4)",
        "Did he ask you to pass anything on to me?"),
     it("B", PB, "indef_decl", "Да, он оставил записку и ___ книгу.", "какой-то", "какую-то",
        ["какую-нибудь", "какой-то", "кое-какую"],
        "A specific book, identity unknown. кни́га is feminine accusative → каку́ю-то кни́гу. Agree, then add -то. (Step 5)",
        "Yes, he left a note and some book."),
     it("B", PB, "indef_decl", "Он разговаривает с ___.", "кто-то", "кем-то",
        ["кем-нибудь", "кое с кем", "кем-либо"],
        "Present statement: a specific person. разгова́ривать с кем? Instrumental of кто → кем-то. кое с кем would mean “with a person I know but won’t name.” (Steps 3, 4 and 7)",
        "He is talking with somebody."),
     it("B", PB, "indef", "Ты ___ знаешь о новой программе правительства?", "что-нибудь", "что-нибудь",
        ["что-то", "кое-что", "ничего"],
        "Question → -нибудь. знать что? (Step 3)",
        "Do you know anything about the government’s new programme?"),
     it("B", PB, "indef_decl", "Да, говорили о ___ реформах.", "какой-то", "каких-то",
        ["каких-нибудь", "какими-то", "кое-каких"],
        "Specific unidentified reforms. о + prepositional plural: о каки́х-то рефо́рмах. (Step 5)",
        "Yes, they talked about some reforms."),
     it("B", PB, "indef_decl", "Расскажи мне о ___.", "что-нибудь", "чём-нибудь",
        ["чём-то", "кое о чём", "что-нибудь"],
        "Imperative → -нибудь. расска́зывать о чём? Prepositional of что → чём-нибудь. The preposition stays in front. (Steps 3 and 4)",
        "Tell me about something."),
     it("B", PB, "indef_decl", "О ___ хорошем.", "что-нибудь", "чём-нибудь",
        ["чём-то", "кое о чём", "чему-нибудь"],
        "Still a suggestion, so -нибудь. о + prepositional: о чём-нибудь хоро́шем. Prepositional is о чём (ё), not о чем. (Step 4)",
        "About something nice."),
     it("B", PB, "indef", "___ видел моё пальто?", "кто-нибудь", "Кто-нибудь",
        ["Кто-то", "Кое-кто", "Никто"],
        "Question → -нибудь. Nominative subject. (Step 3)",
        "Has anybody seen my coat?"),
     it("B", PB, "indef_decl", "Да, оно лежит под ___ плащом.", "чей-то", "чьим-то",
        ["чьим-нибудь", "чей-то", "чьего-то"],
        "A specific unknown owner. под + instrumental. чей agrees with плащ (masculine) → чьим-то плащо́м. (Step 5)",
        "Yes, it’s lying under somebody’s raincoat."),
     it("B", PB, "indef_decl", "Ты уже с ___ познакомился в Москве?", "кто-нибудь", "кем-нибудь",
        ["кем-то", "кое с кем", "кому-нибудь"],
        "Question → -нибудь. познако́миться с кем? Instrumental of кто → кем-нибудь. (Steps 3 and 4)",
        "Have you already met anybody in Moscow?"),
     it("B", PB, "indef_decl", "Давай посмотрим ___ фильм сегодня вечером.", "какой-нибудь", "какой-нибудь",
        ["какой-то", "кое-какой", "никакой"],
        "Suggestion: any film will do. фильм is masculine accusative (inanimate) → како́й-нибудь. (Steps 3 and 5)",
        "Let’s watch some film this evening."),
     it("B", PB, "indef_decl", "Давай поедем в ___ страну.", "какой-нибудь", "какую-нибудь",
        ["какую-то", "какой-нибудь", "кое-какую"],
        "Suggestion + feminine accusative (в + destination): в каку́ю-нибудь страну́, not в какой-нибудь. (Steps 3 and 5)",
        "Let’s go to some country."),
     it("B", PB, "indef", "Если ___ позвонит, скажи, что меня нет.", "кто-нибудь", "кто-нибудь",
        ["кто-то", "кое-кто", "никто"],
        "Conditions (е́сли…) take -нибудь: we don’t know whether anyone will ring. (Step 3)",
        "If anybody rings, say I’m not in."),
     it("B", PB, "indef", "Я читал ___ интересное о Беларуси.", "что-то", "что-то",
        ["что-нибудь", "кое-что", "ничего"],
        "Past statement: a specific (if vaguely remembered) thing. что-то интере́сное (neuter adjective agreeing with что). (Steps 3 and 4)",
        "I read something interesting about Belarus."),

     # C · 10
     it("C", PC, "indef", "Ты ___ ездил в Беларуси?", "куда-нибудь", "куда-нибудь",
        ["куда-то", "кое-куда", "где-нибудь"],
        "Question + motion (куда́?, not где?). е́здить куда́? куда́-нибудь, not где́-нибудь. (Steps 3, 6 and 8)",
        "Did you go anywhere in Belarus?"),
     it("C", PC, "indef", "Мой телефон лежит ___ в комнате.", "где-то", "где-то",
        ["где-нибудь", "кое-где", "куда-то"],
        "Present statement + location (где?, not куда?): a specific unknown place. куда́-то would be “to somewhere.” (Steps 3, 6 and 8)",
        "My phone is lying somewhere in the room."),
     it("C", PC, "indef", "Он приехал ___, кажется из Минска.", "откуда-то", "откуда-то",
        ["откуда-нибудь", "кое-откуда", "куда-то"],
        "A specific origin, not fully known. отку́да-нибудь would fit a question or a suggestion. (Steps 3 and 6)",
        "He arrived from somewhere — from Minsk, I think."),
     it("C", PC, "indef", "Я купил ___ к ужину. (I know what, but I’m not saying.)", "кое-что", "кое-что",
        ["что-то", "что-нибудь", "ничего"],
        "кое- marks “I know, I won’t tell,” not “I don’t know.” ко́е-что, not что-то and not что-нибудь. (Steps 1 and 7)",
        "I bought a certain something for dinner. (I know what, but I’m not saying.)"),
     it("C", PC, "indef", "Мы ездили ___ на выходные. (We know where; we’re not saying.)", "кое-куда", "кое-куда",
        ["куда-то", "куда-нибудь", "никуда"],
        "A known-but-unstated destination takes кое-куда, not куда-то. (Steps 6 and 7)",
        "We went to a certain place for the weekend. (We know where; we’re not saying.)"),
     it("C", PC, "indef_decl", "Он разговаривает ___ из офиса.", "кое-кто", "кое с кем",
        ["с кем-то", "с кем-нибудь", "с кое-кем"],
        "A known-but-unstated person, plus a preposition: the preposition splits кое-. Never *с кое-кем. The pronoun is still instrumental (кем). (Steps 7 and 8)",
        "He is talking with a certain person from the office. (I know who.)"),
     it("C", PC, "indef", "Он ___ молчит.", "почему-то", "почему-то",
        ["почему-нибудь", "зачем-то", "как-то"],
        "почему-то is the everyday “for some reason.” почему-нибудь is rare and not used here. (Steps 6 and 8)",
        "For some reason he is silent."),
     it("C", PC, "indef_trap", "Он сделал работу ___. (sloppily)", "кое-как", "кое-как",
        ["как-то", "как-нибудь", "кое-что"],
        "кое-как is an idiom meaning “sloppily,” not “in a certain way I won’t describe.” (Step 8)",
        "He did the work sloppily / in a slapdash way."),
     it("C", PC, "indef_trap", "___ не звонил вчера.", "никто", "Никто",
        ["Кто-нибудь", "Кто-то", "Кое-кто"],
        "After negation use the ни- series: никто не звонил. Never *не кто-нибудь or *кто-то не in this meaning. The verb still has не. (Steps 1 and 8)",
        "Nobody rang yesterday."),
     it("C", PC, "indef_trap", "Сделай домашнюю работу ___, не сегодня.", "как-нибудь", "как-нибудь",
        ["как-то", "кое-как", "когда-нибудь"],
        "как-нибудь here is “sometime / in some way, later.” как-то would be “somehow (in a particular way)” or “once.” кое-как would mean “sloppily.” (Steps 6 and 8)",
        "Do the homework sometime / some way or other — not today."),
    ]
    assert len(EX) == 40, len(EX)
    # unique sentences
    ss = [e["s"] for e in EX]
    assert len(ss) == len(set(ss)), [s for s in ss if ss.count(s) > 1]
    for e in EX:
        assert e["a"] not in e["d"], e
        assert len(e["d"]) == 3, e
        assert "Step" in e["ex"], e["s"]

    return {
      "id": "LI",
      "title": "Indefinite pronouns: -то, -нибудь, кое-",
      "goal": "By the end you'll choose -то (specific but unknown), -нибудь (any / unspecified) or кое- (I know but won’t say), decline кто-то / что-то / какой-то / чей-то, and split кое- around a preposition: Кто-то звонит. Купи что-нибудь. Я купил кое-что. Он говорит кое с кем.",
      "minutes": "20–25 min to read, then %d exercises" % len(EX),
      "sections": S,
      "parts": {"A": PA, "B": PB, "C": PC},
      "practice": {
        "title": "Now use it: write to your tutor",
        "text": "Answer in chat: Did anybody ring you this week? Did you go anywhere, buy anything, or meet anyone? Write 5 sentences: one with -то (a specific but unknown person or thing), one question or давай / хочу with -нибудь, one declined form (кого-то, чем-нибудь, о чём-то, какую-нибудь…), one with кое- (including a split preposition if you can: кое с кем, кое о чём), and one trap (никто / ничего, кое-как, когда-то vs когда-нибудь, or где-то vs куда-то).",
        "examples": ["Кто-то оставил мне записку.", "Ты когда-нибудь был в России?", "Давай куда-нибудь пойдём.", "Я купил кое-что к ужину.", "Он разговаривает кое с кем."]
      },
      "exercises": EX,
    }
