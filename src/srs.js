// Vocabulary Spaced Repetition (SRS) + Today panel (localStorage + cloud sync hook).
(function () {
  "use strict";
  var KEY = "ruDrills.srs.v1";
  var MKEY = "ruDrills.srs.syncmeta.v1";
  var ISL_KEY = "ruDrills.islands.v1";
  var INT = [1, 2, 4, 7, 15, 30, 60];
  var DEFAULT_NEW = 7;
  var DEFAULT_CAP = 100;

  var $ = function (id) { return document.getElementById(id); };
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }
  function clone(x) { return JSON.parse(JSON.stringify(x)); }
  function ymd(d) {
    return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  }
  function today() {
    if (window.__srsToday && /^\d{4}-\d\d-\d\d$/.test(window.__srsToday)) return window.__srsToday;
    var q = new URLSearchParams(location.search).get("today");
    return q && /^\d{4}-\d\d-\d\d$/.test(q) ? q : ymd(new Date());
  }
  function addDays(s, n) {
    var a = s.split("-").map(Number);
    var d = new Date(Date.UTC(a[0], a[1] - 1, a[2] + n));
    return d.toISOString().slice(0, 10);
  }
  function shuffle(arr) {
    var a = arr.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var tmp = a[i]; a[i] = a[j]; a[j] = tmp;
    }
    return a;
  }
  function fmtDays(n) {
    if (n === 1) return "1d";
    return n + "d";
  }
  function fmtDueDate(iso, t) {
    if (iso <= t) return "today";
    if (iso === addDays(t, 1)) return "tomorrow";
    var a = iso.split("-").map(Number);
    var d = new Date(Date.UTC(a[0], a[1] - 1, a[2]));
    var months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
    return months[d.getUTCMonth()] + " " + d.getUTCDate();
  }
  function wordKey(w) { return w.theme + "::" + w.ru; }

  // ---------- state ----------
  function blank() {
    return {
      v: 1,
      cards: {},
      excluded: {},
      settings: { newPerDay: DEFAULT_NEW, reviewCap: DEFAULT_CAP, disabledThemes: {}, updatedAt: 0 },
      cramQueue: [],
      history: {},
      streak: { last: "", count: 0 },
      session: null
    };
  }
  function normState(x) {
    var b = blank();
    if (!x || typeof x !== "object") x = {};
    var o = clone(b);
    if (x.cards && typeof x.cards === "object") o.cards = clone(x.cards);
    if (x.excluded && typeof x.excluded === "object") {
      o.excluded = {};
      for (var ek in x.excluded) {
        var ev = x.excluded[ek];
        if (ev && typeof ev === "object") {
          o.excluded[ek] = { on: !!ev.on, at: Number(ev.at) || 0, ru: ev.ru || "", en: ev.en || "", theme: ev.theme || "" };
        } else if (ev === true) {
          o.excluded[ek] = { on: true, at: 0, ru: "", en: "", theme: "" };
        }
      }
    }
    if (x.settings && typeof x.settings === "object") {
      var np = parseInt(x.settings.newPerDay, 10);
      var rc = parseInt(x.settings.reviewCap, 10);
      o.settings.newPerDay = isNaN(np) ? DEFAULT_NEW : Math.max(0, Math.min(20, np));
      o.settings.reviewCap = isNaN(rc) ? DEFAULT_CAP : Math.max(1, Math.min(500, rc));
      o.settings.disabledThemes = (x.settings.disabledThemes && typeof x.settings.disabledThemes === "object") ? clone(x.settings.disabledThemes) : {};
      o.settings.updatedAt = Number(x.settings.updatedAt) || 0;
    }
    if (Array.isArray(x.cramQueue)) o.cramQueue = x.cramQueue.filter(function (k) { return typeof k === "string"; });
    if (x.history && typeof x.history === "object") o.history = clone(x.history);
    if (x.streak && typeof x.streak === "object") o.streak = { last: String(x.streak.last || ""), count: Number(x.streak.count) || 0 };
    if (x.session && typeof x.session === "object" && Array.isArray(x.session.items)) o.session = clone(x.session);
    return o;
  }

  var S = blank();
  var view = "review"; // "review" | "settings"
  var cramTarget = null; // { theme, keys }
  var saveHooks = [];
  var applying = false;

  function getMeta() { try { return JSON.parse(localStorage.getItem(MKEY) || "null") || {}; } catch (e) { return {}; } }
  function setMeta(m) { try { localStorage.setItem(MKEY, JSON.stringify(m)); } catch (e) {} }
  function load() {
    var raw = null;
    try { raw = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) { raw = null; }
    S = normState(raw);
  }
  function save() {
    if (!applying) {
      var m = getMeta();
      m.updatedAt = Date.now();
      setMeta(m);
    }
    try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {}
    if (!applying) {
      saveHooks.forEach(function (f) { try { f(); } catch (e) {} });
    }
  }
  function withMeta(x) {
    var m = getMeta(), o = clone(x || S);
    if (m.updatedAt) o.updatedAt = m.updatedAt;
    return o;
  }
  function hasProgress(x) {
    x = x || S;
    return !!(
      Object.keys(x.cards || {}).length ||
      Object.keys(x.excluded || {}).length ||
      Object.keys(x.history || {}).length ||
      (x.cramQueue && x.cramQueue.length) ||
      (x.settings && x.settings.updatedAt) ||
      (x.streak && x.streak.count)
    );
  }

  // ---------- merge (local + cloud) ----------
  function mergeCard(a, b) {
    if (!a) return clone(b);
    if (!b) return clone(a);
    var ra = a.reps || 0, rb = b.reps || 0;
    if (ra !== rb) return clone(ra > rb ? a : b);
    var la = a.last || "", lb = b.last || "";
    if (la !== lb) return clone(la > lb ? a : b);
    var da = a.due || "", db = b.due || "";
    if (da !== db) return clone(da > db ? a : b);
    return clone(b);
  }
  function mergeState(localRaw, cloudRaw) {
    var a = normState(localRaw), b = normState(cloudRaw);
    var out = blank();
    var allCards = {};
    var k;
    for (k in a.cards) allCards[k] = 1;
    for (k in b.cards) allCards[k] = 1;
    for (k in allCards) out.cards[k] = mergeCard(a.cards[k], b.cards[k]);

    // Excluded: per key, newer timestamp wins (so a restore newer than an exclude wins);
    // on equal timestamps, union (on: true wins).
    var allEx = {};
    for (k in a.excluded) allEx[k] = 1;
    for (k in b.excluded) allEx[k] = 1;
    for (k in allEx) {
      var ea = a.excluded[k], eb = b.excluded[k];
      if (!ea) out.excluded[k] = clone(eb);
      else if (!eb) out.excluded[k] = clone(ea);
      else if ((ea.at || 0) !== (eb.at || 0)) out.excluded[k] = clone((ea.at || 0) > (eb.at || 0) ? ea : eb);
      else out.excluded[k] = clone(ea.on ? ea : eb);
    }

    // Settings: most recently changed wins
    var saU = (a.settings && a.settings.updatedAt) || 0;
    var sbU = (b.settings && b.settings.updatedAt) || 0;
    out.settings = clone(saU > sbU ? a.settings : b.settings);

    // Cram queue: union minus already-introduced cards and currently-excluded words
    var seenCram = {};
    (a.cramQueue || []).concat(b.cramQueue || []).forEach(function (ck) {
      if (!seenCram[ck] && !out.cards[ck] && !(out.excluded[ck] && out.excluded[ck].on)) {
        seenCram[ck] = 1;
        out.cramQueue.push(ck);
      }
    });

    // History: max per date
    var allH = {};
    for (k in a.history) allH[k] = 1;
    for (k in b.history) allH[k] = 1;
    for (k in allH) {
      var ha = a.history[k] || {}, hb = b.history[k] || {};
      out.history[k] = {
        reviews: Math.max(ha.reviews || 0, hb.reviews || 0),
        newWords: Math.max(ha.newWords || 0, hb.newWords || 0),
        cram: Math.max(ha.cram || 0, hb.cram || 0),
        graded: Math.max(ha.graded || 0, hb.graded || 0)
      };
    }

    // Streak: later last date wins, tie -> higher count
    if (a.streak.last !== b.streak.last) {
      out.streak = clone(a.streak.last > b.streak.last ? a.streak : b.streak);
    } else {
      out.streak = { last: a.streak.last, count: Math.max(a.streak.count || 0, b.streak.count || 0) };
    }

    // Session: newer date wins; same date -> more progress, tie -> newer updatedAt
    var sA = a.session, sB = b.session;
    if (!sA) out.session = sB ? clone(sB) : null;
    else if (!sB) out.session = clone(sA);
    else if (sA.date !== sB.date) out.session = clone(sA.date > sB.date ? sA : sB);
    else {
      var pA = sA.i || 0, pB = sB.i || 0;
      if (pA !== pB) out.session = clone(pA > pB ? sA : sB);
      else out.session = clone(((localRaw && localRaw.updatedAt) || 0) > ((cloudRaw && cloudRaw.updatedAt) || 0) ? sA : sB);
    }
    return out;
  }

  // ---------- word catalog helpers ----------
  function getWords() {
    return (window.RuApp && window.RuApp.getWords) ? window.RuApp.getWords() : [];
  }
  function wordMap() {
    var m = {};
    getWords().forEach(function (w) { m[wordKey(w)] = w; });
    return m;
  }
  function allThemes() {
    var t = [];
    getWords().forEach(function (w) { if (t.indexOf(w.theme) < 0) t.push(w.theme); });
    return t;
  }
  function isExcluded(key) { return !!(S.excluded[key] && S.excluded[key].on); }
  function isThemeEnabled(th) { return !(S.settings.disabledThemes && S.settings.disabledThemes[th]); }
  function isDue(c, t) { return !!(c && c.reps > 0 && c.due <= t); }

  // ---------- SRS scheduling ----------
  function nextSchedule(card, kind, grade) {
    if (grade === "again") return { box: 0, days: 1, reShow: true };
    if (kind === "again") return { box: 0, days: 1, reShow: false };
    var hasCard = !!(card && card.reps > 0 && typeof card.box === "number" && card.box >= 0);
    if (grade === "hard") {
      var hb = hasCard ? Math.min(6, Math.max(0, card.box)) : 0;
      return { box: hb, days: INT[hb], reShow: false };
    }
    if (grade === "good") {
      var gb = hasCard ? Math.min(6, card.box + 1) : 0;
      return { box: gb, days: INT[gb], reShow: false };
    }
    // easy
    var eb = hasCard ? Math.min(6, card.box + 2) : 1;
    return { box: eb, days: INT[eb], reShow: false };
  }

  function histFor(t) {
    var h = S.history[t];
    return h ? { reviews: h.reviews || 0, newWords: h.newWords || 0, cram: h.cram || 0, graded: h.graded || 0 } : { reviews: 0, newWords: 0, cram: 0, graded: 0 };
  }

  function summaryForToday() {
    var t = today(), wm = wordMap(), h = histFor(t);
    var dueKeys = [];
    for (var k in S.cards) {
      if (!wm[k] || isExcluded(k)) continue;
      if (isDue(S.cards[k], t)) dueKeys.push(k);
    }
    dueKeys.sort(function (a, b) {
      var ca = S.cards[a], cb = S.cards[b];
      if (ca.due !== cb.due) return ca.due < cb.due ? -1 : 1;
      if ((ca.last || "") !== (cb.last || "")) return (ca.last || "") < (cb.last || "") ? -1 : 1;
      return a < b ? -1 : 1;
    });
    var remCap = Math.max(0, S.settings.reviewCap - h.reviews);
    var dueNow = Math.min(dueKeys.length, remCap);
    var overflow = Math.max(0, dueKeys.length - remCap);

    var cramKeys = S.cramQueue.filter(function (k) { return !!wm[k] && !isExcluded(k) && !S.cards[k]; });
    var cramSet = {};
    cramKeys.forEach(function (k) { cramSet[k] = 1; });

    var newPool = [];
    getWords().forEach(function (w) {
      var k = wordKey(w);
      if (!S.cards[k] && !isExcluded(k) && !cramSet[k] && isThemeEnabled(w.theme)) newPool.push(k);
    });
    var remNew = Math.max(0, S.settings.newPerDay - h.newWords);
    var newAvail = Math.min(newPool.length, remNew);

    var learned = 0;
    for (var ck in S.cards) { if (wm[ck] && !isExcluded(ck) && S.cards[ck].reps > 0) learned++; }

    var pendingAgain = 0;
    if (S.session && S.session.date === t) {
      for (var i = S.session.i; i < S.session.items.length; i++) {
        if (S.session.items[i].kind === "again") pendingAgain++;
      }
    }

    return {
      today: t,
      dueTotal: dueKeys.length,
      dueNow: dueNow,
      overflow: overflow,
      cramCount: cramKeys.length,
      newAvail: newAvail,
      newPoolCount: newPool.length,
      pendingAgain: pendingAgain,
      doneToday: h.graded,
      reviewsDone: h.reviews,
      newDone: h.newWords,
      cramDone: h.cram,
      learned: learned
    };
  }

  function avoidConsecutiveDuplicate(ss) {
    if (!ss || !ss.lastKey || ss.i >= ss.items.length) return;
    if (ss.items[ss.i].key !== ss.lastKey) return;
    for (var j = ss.i + 1; j < ss.items.length; j++) {
      if (ss.items[j].key !== ss.lastKey) {
        var tmp = ss.items[ss.i];
        ss.items[ss.i] = ss.items[j];
        ss.items[j] = tmp;
        return;
      }
    }
  }

  function ensureSession(mutate) {
    var t = today(), wm = wordMap(), h = histFor(t);
    var ss = S.session;
    var fresh = !ss || ss.date !== t;
    if (fresh) {
      ss = { date: t, items: [], i: 0, flipped: false, lastKey: null };
    } else {
      // Reconcile remaining items (from ss.i onward) against exclusions, deleted words, disabled sets, and cap
      var kept = ss.items.slice(0, ss.i);
      var rem = ss.items.slice(ss.i);
      rem.forEach(function (it) {
        var w = wm[it.key];
        if (!w || isExcluded(it.key)) return;
        if (it.kind === "new" && (!isThemeEnabled(w.theme) || S.cards[it.key])) return;
        if (it.kind === "review" && !isDue(S.cards[it.key], t)) return;
        kept.push(it);
      });
      ss.items = kept;
    }

    // Track keys already in remaining queue
    var inRem = {};
    var remRev = 0, remNew = 0;
    for (var idx = ss.i; idx < ss.items.length; idx++) {
      var it = ss.items[idx];
      inRem[it.key] = 1;
      if (it.kind === "review") remRev++;
      else if (it.kind === "new") remNew++;
    }

    // 1. Due reviews (most overdue first, up to reviewCap)
    var dueKeys = [];
    for (var k in S.cards) {
      if (!wm[k] || isExcluded(k) || inRem[k]) continue;
      if (isDue(S.cards[k], t)) dueKeys.push(k);
    }
    dueKeys.sort(function (a, b) {
      var ca = S.cards[a], cb = S.cards[b];
      if (ca.due !== cb.due) return ca.due < cb.due ? -1 : 1;
      if ((ca.last || "") !== (cb.last || "")) return (ca.last || "") < (cb.last || "") ? -1 : 1;
      return a < b ? -1 : 1;
    });
    var needRev = Math.max(0, S.settings.reviewCap - h.reviews - remRev);
    var addRevs = [];
    for (var r = 0; r < dueKeys.length && addRevs.length < needRev; r++) {
      addRevs.push({ key: dueKeys[r], kind: "review" });
      inRem[dueKeys[r]] = 1;
    }

    // Trim excess remaining reviews if cap was lowered
    var maxRemRev = Math.max(0, S.settings.reviewCap - h.reviews);
    if (remRev > maxRemRev) {
      var keptR = ss.items.slice(0, ss.i), rCount = 0;
      for (var ri = ss.i; ri < ss.items.length; ri++) {
        if (ss.items[ri].kind === "review") {
          if (rCount < maxRemRev) { keptR.push(ss.items[ri]); rCount++; }
        } else keptR.push(ss.items[ri]);
      }
      ss.items = keptR;
    }

    // 2. Crammed words (beyond daily new limit)
    var addCrams = [];
    S.cramQueue = S.cramQueue.filter(function (ck) { return !!wm[ck] && !isExcluded(ck) && !S.cards[ck]; });
    S.cramQueue.forEach(function (ck) {
      if (!inRem[ck]) {
        addCrams.push({ key: ck, kind: "cram" });
        inRem[ck] = 1;
      }
    });

    // 3. New words (up to newPerDay, randomly picked from enabled sets)
    var maxRemNew = Math.max(0, S.settings.newPerDay - h.newWords);
    if (remNew > maxRemNew) {
      var keptN = ss.items.slice(0, ss.i), nCount = 0;
      for (var ni = ss.i; ni < ss.items.length; ni++) {
        if (ss.items[ni].kind === "new") {
          if (nCount < maxRemNew) { keptN.push(ss.items[ni]); nCount++; }
        } else keptN.push(ss.items[ni]);
      }
      ss.items = keptN;
      remNew = nCount;
    }
    var needNew = Math.max(0, maxRemNew - remNew);
    var addNews = [];
    if (needNew > 0) {
      var pool = [];
      getWords().forEach(function (w) {
        var wk = wordKey(w);
        if (!S.cards[wk] && !isExcluded(wk) && !inRem[wk] && isThemeEnabled(w.theme)) pool.push(wk);
      });
      pool = shuffle(pool);
      for (var p = 0; p < pool.length && addNews.length < needNew; p++) {
        addNews.push({ key: pool[p], kind: "new" });
        inRem[pool[p]] = 1;
      }
    }

    // Keep ordering: due reviews -> cram -> new -> again (for remaining items)
    if (addRevs.length || addCrams.length || addNews.length || fresh) {
      var donePart = ss.items.slice(0, ss.i);
      var remPart = ss.items.slice(ss.i);
      var qRev = remPart.filter(function (x) { return x.kind === "review"; }).concat(addRevs);
      var qCram = remPart.filter(function (x) { return x.kind === "cram"; }).concat(addCrams);
      var qNew = remPart.filter(function (x) { return x.kind === "new"; }).concat(addNews);
      var qAgain = remPart.filter(function (x) { return x.kind === "again"; });
      // Sort reviews most overdue first
      qRev.sort(function (a, b) {
        var ca = S.cards[a.key], cb = S.cards[b.key];
        if (!ca || !cb) return 0;
        if (ca.due !== cb.due) return ca.due < cb.due ? -1 : 1;
        return a.key < b.key ? -1 : 1;
      });
      ss.items = donePart.concat(qRev, qCram, qNew, qAgain);
    }

    avoidConsecutiveDuplicate(ss);
    S.session = ss;
    if (mutate) save();
    return ss;
  }

  function gradeCurrent(grade) {
    var ss = S.session;
    if (!ss || ss.i >= ss.items.length) return;
    var it = ss.items[ss.i];
    var t = today();
    var c = S.cards[it.key] ? clone(S.cards[it.key]) : { box: -1, reps: 0, lapses: 0, due: t, last: "", added: t };
    var sched = nextSchedule(c, it.kind, grade);

    if (grade === "again") {
      c.box = 0;
      c.lapses = (c.lapses || 0) + 1;
      c.due = addDays(t, 1);
      // Queue re-show later in the same session if not already queued after ss.i
      var alreadyQueued = false;
      for (var j = ss.i + 1; j < ss.items.length; j++) {
        if (ss.items[j].key === it.key) { alreadyQueued = true; break; }
      }
      if (!alreadyQueued) {
        ss.items.push({ key: it.key, kind: "again" });
      }
    } else {
      c.box = sched.box;
      c.due = addDays(t, sched.days);
    }
    c.reps = (c.reps || 0) + 1;
    c.last = t;
    if (!c.added) c.added = t;
    S.cards[it.key] = c;

    // Remove from cramQueue once introduced
    var ci = S.cramQueue.indexOf(it.key);
    if (ci >= 0) S.cramQueue.splice(ci, 1);

    // Update history
    if (!S.history[t]) S.history[t] = { reviews: 0, newWords: 0, cram: 0, graded: 0 };
    S.history[t].graded = (S.history[t].graded || 0) + 1;
    if (it.kind === "review") S.history[t].reviews = (S.history[t].reviews || 0) + 1;
    else if (it.kind === "new") S.history[t].newWords = (S.history[t].newWords || 0) + 1;
    else if (it.kind === "cram") S.history[t].cram = (S.history[t].cram || 0) + 1;

    // Update streak
    if (S.streak.last !== t) {
      S.streak.count = (S.streak.last === addDays(t, -1)) ? (S.streak.count || 0) + 1 : 1;
      S.streak.last = t;
    }

    ss.lastKey = it.key;
    ss.i++;
    ss.flipped = false;
    avoidConsecutiveDuplicate(ss);
    save();
    render();
    renderToday();
  }

  function excludeCurrent() {
    var ss = S.session;
    if (!ss || ss.i >= ss.items.length) return;
    var it = ss.items[ss.i];
    var w = wordMap()[it.key];
    S.excluded[it.key] = {
      on: true,
      at: Date.now(),
      ru: w ? w.ru : it.key.split("::").slice(1).join("::"),
      en: w ? w.en : "",
      theme: w ? w.theme : it.key.split("::")[0]
    };
    // Remove all remaining occurrences of this key from session and cramQueue
    var before = ss.items.slice(0, ss.i);
    var after = ss.items.slice(ss.i).filter(function (x) { return x.key !== it.key; });
    ss.items = before.concat(after);
    S.cramQueue = S.cramQueue.filter(function (k) { return k !== it.key; });
    ss.flipped = false;
    ensureSession(false);
    save();
    showToast("Excluded “" + S.excluded[it.key].ru + "” from spaced repetition.");
    render();
    renderToday();
  }

  function restoreWord(key) {
    var ex = S.excluded[key];
    if (!ex) return;
    S.excluded[key] = { on: false, at: Date.now(), ru: ex.ru || "", en: ex.en || "", theme: ex.theme || "" };
    ensureSession(false);
    save();
    showToast("Restored “" + (ex.ru || key) + "”.");
    render();
    renderToday();
  }

  function unintroducedInTheme(theme) {
    var out = [];
    getWords().forEach(function (w) {
      if (w.theme !== theme) return;
      var k = wordKey(w);
      if (!S.cards[k] && !isExcluded(k) && S.cramQueue.indexOf(k) < 0) out.push(k);
    });
    return out;
  }

  function openCramConfirm(theme) {
    var keys = unintroducedInTheme(theme);
    if (!keys.length) {
      showToast("All words in “" + theme + "” are already in your rotation (or excluded).");
      return;
    }
    cramTarget = { theme: theme, keys: keys };
    if (window.RuApp && window.RuApp.openTab) window.RuApp.openTab("srs");
    render();
  }

  function confirmCram() {
    if (!cramTarget) return;
    var theme = cramTarget.theme, keys = cramTarget.keys;
    keys.forEach(function (k) {
      if (S.cramQueue.indexOf(k) < 0 && !S.cards[k] && !isExcluded(k)) S.cramQueue.push(k);
    });
    cramTarget = null;
    view = "review";
    ensureSession(true);
    showToast("Added " + keys.length + " words from “" + theme + "” to today's review.");
    render();
    renderToday();
  }

  function showToast(msg) {
    var el = $("toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.remove("hidden");
    clearTimeout(showToast._t);
    showToast._t = setTimeout(function () { el.classList.add("hidden"); }, 3500);
  }

  // ---------- next due date helper ----------
  function nextDueInfo() {
    var t = today(), wm = wordMap();
    var minDue = null, counts = {};
    for (var k in S.cards) {
      var c = S.cards[k];
      if (!wm[k] || isExcluded(k) || !c || !c.reps || !c.due) continue;
      if (c.due > t) {
        counts[c.due] = (counts[c.due] || 0) + 1;
        if (!minDue || c.due < minDue) minDue = c.due;
      }
    }
    return minDue ? { date: minDue, count: counts[minDue], label: fmtDueDate(minDue, t) } : null;
  }

  // ---------- Today panel ----------
  function islandsTodayInfo() {
    var t = today();
    var raw = null;
    try { raw = JSON.parse(localStorage.getItem(ISL_KEY) || "null"); } catch (e) { raw = null; }
    if (!raw || typeof raw !== "object") return { due: 0, doneToday: 0, done: false };
    var due = 0, cards = raw.cards || {};
    for (var id in cards) {
      var c = cards[id];
      if (c && c.reps > 0 && c.due <= t) due++;
    }
    var doneToday = (raw.history && raw.history[t]) ? raw.history[t] : 0;
    var ss = raw.session;
    var done = !!((ss && ss.date === t && ss.stage === "done") || doneToday >= 10);
    return { due: due, doneToday: doneToday, done: done };
  }

  function nextLessonInfo() {
    var course = (window.RuApp && window.RuApp.getCourse) ? window.RuApp.getCourse() : { course: [], lessons: {} };
    var lp = (window.RuApp && window.RuApp.getLessonProgress) ? window.RuApp.getLessonProgress() : { lessons: {} };
    var cyc = (window.RuApp && window.RuApp.getCycles) ? window.RuApp.getCycles() : {};
    var t = today();
    var lessonsMap = (lp && lp.lessons) || {};
    var doneToday = false;
    for (var lid in lessonsMap) {
      var p = lessonsMap[lid];
      if (p && p.completed && p.lastDate) {
        var dt = new Date(p.lastDate);
        if (!isNaN(dt.getTime()) && ymd(dt) === t) { doneToday = true; break; }
      }
    }
    var readyList = (course.course || []).filter(function (c) { return !!(course.lessons && course.lessons[c.id]); });
    var next = null;
    for (var i = 0; i < readyList.length; i++) {
      var c = readyList[i];
      var prog = lessonsMap[c.id];
      if (!prog || !prog.completed) { next = c; break; }
    }
    if (!next) {
      return { id: null, label: "All lessons complete!", done: true, inProgress: false };
    }
    var run = cyc["L|" + next.id];
    var inProg = !!(run && run.pos > 0);
    var prefix = (next.review || next.n == null) ? next.title : ("Lesson " + next.n + ": " + next.title);
    var label = (inProg ? "Continue " : "") + prefix;
    return { id: next.id, label: label, done: doneToday, inProgress: inProg };
  }

  function renderToday() {
    var el = $("todayPanel");
    if (!el) return;
    var sum = summaryForToday();
    var ss = S.session;
    var remCount = 0;
    if (ss && ss.date === sum.today) {
      for (var i = ss.i; i < ss.items.length; i++) {
        if (!isExcluded(ss.items[i].key)) remCount++;
      }
      // Also account for any due/new/cram not yet materialized in session
      var remDue = 0, remNew = 0, remCram = 0;
      for (var j = ss.i; j < ss.items.length; j++) {
        var knd = ss.items[j].kind;
        if (knd === "review") remDue++;
        else if (knd === "new") remNew++;
        else if (knd === "cram") remCram++;
      }
      var displayDue = Math.max(remDue, sum.dueNow);
      var displayNew = Math.max(remNew, sum.newAvail) + Math.max(remCram, sum.cramCount);
      var vocabDone = (displayDue === 0 && displayNew === 0 && sum.pendingAgain === 0 && remCount === 0);
    } else {
      var displayDue = sum.dueNow;
      var displayNew = sum.newAvail + sum.cramCount;
      var vocabDone = (displayDue === 0 && displayNew === 0);
    }

    var vocabText;
    if (vocabDone) {
      vocabText = sum.doneToday > 0
        ? "Vocab: Done for today (" + sum.doneToday + " reviewed)"
        : "Vocab: Nothing due today";
    } else {
      var parts = [];
      if (displayDue > 0) parts.push(displayDue + " review" + (displayDue === 1 ? "" : "s") + " due");
      if (displayNew > 0) parts.push(displayNew + " new word" + (displayNew === 1 ? "" : "s"));
      if (sum.pendingAgain > 0) parts.push(sum.pendingAgain + " to retry");
      vocabText = "Vocab: " + parts.join(" · ");
    }

    var les = nextLessonInfo();
    var isl = islandsTodayInfo();
    var islText = isl.done
      ? "Language Islands: Done for today"
      : (isl.due > 0
        ? ("Language Islands: " + isl.due + " due today" + (isl.doneToday > 0 ? " (" + isl.doneToday + "/10 done)" : ""))
        : ("Language Islands: 10 phrases today" + (isl.doneToday > 0 ? " (" + isl.doneToday + "/10 done)" : "")));

    var doneN = (vocabDone ? 1 : 0) + (les.done ? 1 : 0) + (isl.done ? 1 : 0);
    var wasOpen = el.hasAttribute("open") || !el.dataset.init;
    el.dataset.init = "1";
    if (wasOpen) el.setAttribute("open", "");

    el.innerHTML =
      '<summary class="today-sum"><span><b>Today · Сегодня</b></span><span class="today-badge">' + doneN + '/3 done</span></summary>' +
      '<div class="today-list">' +
        '<button type="button" class="today-row' + (vocabDone ? " is-done" : "") + '" id="todayVocabBtn">' +
          '<span class="today-chk" aria-hidden="true">' + (vocabDone ? "✓" : "○") + '</span>' +
          '<span class="today-txt"><b>' + esc(vocabText) + '</b><small>Spaced repetition flashcards</small></span>' +
          '<span class="today-go">→</span>' +
        '</button>' +
        '<button type="button" class="today-row' + (les.done ? " is-done" : "") + '" id="todayLessonBtn" data-lid="' + esc(les.id || "") + '">' +
          '<span class="today-chk" aria-hidden="true">' + (les.done ? "✓" : "○") + '</span>' +
          '<span class="today-txt"><b>' + esc(les.label) + '</b><small>' + (les.done ? "Lesson progress saved" : "Next course lesson") + '</small></span>' +
          '<span class="today-go">→</span>' +
        '</button>' +
        '<a class="today-row' + (isl.done ? " is-done" : "") + '" href="islands.html" id="islandsLink">' +
          '<span class="today-chk" aria-hidden="true">' + (isl.done ? "✓" : "○") + '</span>' +
          '<span class="today-txt"><b>🏝️ ' + esc(islText) + '</b><small>Listen, shadow, and say from memory</small></span>' +
          '<span class="today-go">→</span>' +
        '</a>' +
      '</div>';

    $("todayVocabBtn").onclick = function () {
      view = "review";
      if (window.RuApp && window.RuApp.openTab) window.RuApp.openTab("srs");
    };
    $("todayLessonBtn").onclick = function () {
      if (les.id && window.RuApp && window.RuApp.openLesson) {
        window.RuApp.openLesson(les.id);
      } else if (window.RuApp && window.RuApp.openTab) {
        window.RuApp.openTab("lessons");
      }
    };
  }

  // ---------- SRS Area rendering ----------
  function render() {
    var area = $("srsArea");
    if (!area || area.classList.contains("hidden")) return;
    var ss = ensureSession(false);
    var sum = summaryForToday();

    var hdr =
      '<div class="srs-head">' +
        '<button type="button" class="sbtn" id="srsBackBtn">← Home</button>' +
        '<div class="srs-title"><b>Vocab SRS</b><span>' + sum.learned + ' learned · streak ' + (S.streak.last === sum.today || S.streak.last === addDays(sum.today, -1) ? S.streak.count : 0) + 'd</span></div>' +
        '<button type="button" class="sbtn" id="srsSettingsToggle">' + (view === "settings" ? "Back to review" : "⚙ Settings") + '</button>' +
      '</div>';

    var body = "";
    if (cramTarget) {
      body = renderCramModal();
    } else if (view === "settings") {
      body = renderSettings();
    } else {
      body = renderReview(ss, sum);
    }

    area.innerHTML = hdr + body;
    wireArea(ss);
  }

  function renderCramModal() {
    var n = cramTarget.keys.length;
    return '<div class="card srs-cram-box" id="srsCramModal">' +
      '<h2>Study “' + esc(cramTarget.theme) + '” now?</h2>' +
      '<p>This will add all <b>' + n + '</b> unintroduced word' + (n === 1 ? "" : "s") + ' from <b>' + esc(cramTarget.theme) + '</b> to your spaced repetition rotation right now (beyond your daily limit of ' + S.settings.newPerDay + ').</p>' +
      '<p class="muted">Keep in mind those ' + n + ' words will come back as reviews over the next few days.</p>' +
      '<div class="srs-cram-actions">' +
        '<button type="button" class="btn" id="srsCramYes">Add ' + n + ' word' + (n === 1 ? "" : "s") + ' & start</button>' +
        '<button type="button" class="btn quiet" id="srsCramNo">Cancel</button>' +
      '</div>' +
    '</div>';
  }

  function renderReview(ss, sum) {
    var total = ss.items.length;
    var pos = Math.min(ss.i, total);
    var pct = total ? Math.round(100 * pos / total) : 100;
    var prog =
      '<div class="srs-prog">' +
        '<div class="srs-prog-txt"><span id="srsProgTxt">' + pos + ' / ' + total + '</span><span>' + (sum.overflow ? (sum.overflow + ' capped for tomorrow') : (sum.doneToday + ' graded today')) + '</span></div>' +
        '<div class="srs-bar"><div class="srs-bar-fill" style="width:' + pct + '%"></div></div>' +
      '</div>';

    if (!total || ss.i >= total) {
      var nxt = nextDueInfo();
      var nextLine = nxt
        ? ('Next reviews due <b>' + esc(nxt.label) + '</b> (' + nxt.count + ' word' + (nxt.count === 1 ? "" : "s") + ').')
        : 'You’ll get ' + S.settings.newPerDay + ' new words tomorrow.';
      var capLine = sum.overflow
        ? ('<p class="muted">' + sum.overflow + ' more overdue review' + (sum.overflow === 1 ? "" : "s") + ' carried over to tomorrow (daily cap of ' + S.settings.reviewCap + ' reached).</p>')
        : '';
      return prog +
        '<div class="card done" id="srsDone">' +
          '<h2>Отлично! Today’s vocab review is done.</h2>' +
          '<p><b style="font-size:26px">' + sum.doneToday + '</b><br><span class="muted">cards graded today (' + sum.reviewsDone + ' review' + (sum.reviewsDone === 1 ? "" : "s") + ' · ' + sum.newDone + ' new' + (sum.cramDone ? ' · ' + sum.cramDone + ' set study' : '') + ')</span></p>' +
          '<p class="muted">' + nextLine + '</p>' +
          capLine +
          '<button type="button" class="btn" id="srsOpenSets">Study a specific set</button>' +
          '<button type="button" class="btn quiet" id="srsDoneHome">Back to home</button>' +
        '</div>';
    }

    var it = ss.items[ss.i];
    var w = wordMap()[it.key];
    if (!w) {
      ss.i++;
      save();
      return renderReview(ss, sum);
    }
    var card = S.cards[it.key] || null;
    var SP = window.RuSpeech || { accent: function (s) { return s; } };
    var kindTag = it.kind === "new" ? '<span class="tag pos">New</span>'
      : it.kind === "cram" ? '<span class="tag pos">Set study</span>'
      : it.kind === "again" ? '<span class="tag again">Again</span>'
      : '<span class="tag">Review</span>';

    var h = prog + '<div class="card srs-card" id="srsCard">';
    h += '<div class="meta">' + kindTag + '<span class="tag">' + esc(w.theme) + '</span><span class="tag" style="margin-left:auto">' + (ss.i + 1) + ' / ' + total + '</span></div>';

    if (!ss.flipped) {
      // Front: Russian only (plain, no audio icon — let Christopher try pronouncing first)
      h += '<div class="srs-ru" lang="ru" id="srsFrontRu">' + esc(w.ru) + '</div>';
      h += '<p class="muted srs-hint">Say it aloud and recall the meaning, then flip.</p>';
      h += '<button type="button" class="btn" id="srsFlipBtn">Show answer</button>';
      h += '<button type="button" class="linkbtn srs-exbtn" id="srsExcludeBtn">I know this — stop showing it</button>';
    } else {
      // Back: accented Russian + optional audio button + English + grammar + note + 4 grade buttons
      var accRu = SP.accent ? SP.accent(w.ru) : w.ru;
      var posInfo = [];
      if (w.pos) posInfo.push(w.pos);
      if (w.g) posInfo.push({ m: "masc.", f: "fem.", n: "neut.", pl: "plural" }[w.g] || w.g);
      h += '<div class="srs-ru-row" lang="ru">' +
        '<span class="srs-ru" id="srsBackRu">' + esc(accRu) + '</span>' +
        '<button type="button" class="say" id="srsSayBtn" aria-label="Hear pronunciation" title="Hear pronunciation (Shift-click or right-click: slowly)">🔊</button>' +
      '</div>';
      h += '<div class="srs-en" id="srsBackEn">' + esc(w.en) + '</div>';
      if (posInfo.length) h += '<div class="muted" style="text-align:center;margin-bottom:6px">' + esc(posInfo.join(" · ")) + '</div>';
      if (w.note) h += '<div class="note" id="srsBackNote">' + esc(w.note) + '</div>';

      var sAg = nextSchedule(card, it.kind, "again");
      var sHa = nextSchedule(card, it.kind, "hard");
      var sGo = nextSchedule(card, it.kind, "good");
      var sEa = nextSchedule(card, it.kind, "easy");

      h += '<div class="srs-prompt">How well did you know it?</div>';
      h += '<div class="srs-grades">' +
        '<button type="button" class="btn srs-g again" id="gAgain" data-grade="again">Again<small>' + fmtDays(sAg.days) + ' · retry</small></button>' +
        '<button type="button" class="btn srs-g hard" id="gHard" data-grade="hard">Hard<small>' + fmtDays(sHa.days) + '</small></button>' +
        '<button type="button" class="btn srs-g good" id="gGood" data-grade="good">Good<small>' + fmtDays(sGo.days) + '</small></button>' +
        '<button type="button" class="btn srs-g easy" id="gEasy" data-grade="easy">Easy<small>' + fmtDays(sEa.days) + '</small></button>' +
      '</div>';
      h += '<button type="button" class="linkbtn srs-exbtn" id="srsExcludeBtn">I know this — stop showing it</button>';
    }
    h += '</div>';
    return h;
  }

  function renderSettings() {
    var themes = allThemes();
    var words = getWords();
    var h = '<div class="card" id="srsSettings">';
    h += '<h2 style="margin-top:0">Spaced repetition settings</h2>';
    h += '<div class="srs-set-grid">' +
      '<label class="srs-field"><span>New words per day (0–20)</span><input type="number" id="srsNewPerDay" min="0" max="20" value="' + S.settings.newPerDay + '"></label>' +
      '<label class="srs-field"><span>Daily review cap (1–500)</span><input type="number" id="srsReviewCap" min="1" max="500" value="' + S.settings.reviewCap + '"></label>' +
    '</div>';
    h += '<p class="muted" style="margin:6px 0 14px">New words are picked randomly each day from all enabled sets below. Overdue reviews above your daily cap carry over to tomorrow, most overdue first.</p>';

    h += '<h3 style="margin:14px 0 8px">Vocabulary sets</h3>';
    h += '<div class="srs-themes">';
    themes.forEach(function (th, idx) {
      var tw = words.filter(function (w) { return w.theme === th; });
      var learned = tw.filter(function (w) { var c = S.cards[wordKey(w)]; return c && c.reps > 0 && !isExcluded(wordKey(w)); }).length;
      var unintro = unintroducedInTheme(th).length;
      var on = isThemeEnabled(th);
      h += '<div class="srs-theme-row" data-theme-idx="' + idx + '">' +
        '<label class="srs-theme-lbl"><input type="checkbox" class="srs-theme-chk" data-theme="' + esc(th) + '"' + (on ? " checked" : "") + '>' +
        '<span><b>' + esc(th) + '</b><small>' + learned + '/' + tw.length + ' learned' + (unintro ? ' · ' + unintro + ' new left' : ' · all in rotation') + '</small></span></label>' +
        (unintro > 0
          ? '<button type="button" class="sbtn srs-cram-btn" data-cram-theme="' + esc(th) + '">Study set (' + unintro + ')</button>'
          : '<span class="muted" style="font-size:12px">Active</span>') +
      '</div>';
    });
    h += '</div>';

    var excludedKeys = Object.keys(S.excluded).filter(function (k) { return S.excluded[k] && S.excluded[k].on; });
    h += '<h3 style="margin:18px 0 8px">Excluded words (' + excludedKeys.length + ')</h3>';
    if (!excludedKeys.length) {
      h += '<p class="muted">No excluded words yet. Tap “I know this — stop showing it” on any card to permanently skip a word you already know.</p>';
    } else {
      h += '<div class="srs-exlist" id="srsExList">';
      excludedKeys.forEach(function (k) {
        var ex = S.excluded[k];
        h += '<div class="srs-exrow"><span><b>' + esc(ex.ru || k) + '</b>' + (ex.en ? ' — ' + esc(ex.en) : '') + (ex.theme ? ' <small class="muted">· ' + esc(ex.theme) + '</small>' : '') + '</span>' +
          '<button type="button" class="sbtn srs-restore-btn" data-restore="' + esc(k) + '">Restore</button></div>';
      });
      h += '</div>';
    }
    h += '</div>';
    return h;
  }

  function wireArea(ss) {
    var back = $("srsBackBtn");
    if (back) back.onclick = function () {
      cramTarget = null;
      if (window.RuApp && window.RuApp.openTab) window.RuApp.openTab("lessons");
    };
    var tog = $("srsSettingsToggle");
    if (tog) tog.onclick = function () {
      cramTarget = null;
      view = (view === "settings") ? "review" : "settings";
      render();
    };
    var cy = $("srsCramYes");
    if (cy) cy.onclick = confirmCram;
    var cn = $("srsCramNo");
    if (cn) cn.onclick = function () { cramTarget = null; render(); };

    var flip = $("srsFlipBtn");
    if (flip) flip.onclick = function () {
      if (!S.session) return;
      S.session.flipped = true;
      save();
      render();
    };
    var say = $("srsSayBtn");
    if (say) {
      var curW = ss && ss.items[ss.i] ? wordMap()[ss.items[ss.i].key] : null;
      var speakIt = function (slow) {
        if (curW && window.RuSpeech && window.RuSpeech.speak) window.RuSpeech.speak(curW.ru, slow);
      };
      say.onclick = function (ev) { speakIt(!!ev.shiftKey); };
      say.oncontextmenu = function (ev) { ev.preventDefault(); speakIt(true); };
    }
    Array.prototype.forEach.call(document.querySelectorAll(".srs-g"), function (btn) {
      btn.onclick = function () { gradeCurrent(btn.dataset.grade); };
    });
    var exBtn = $("srsExcludeBtn");
    if (exBtn) exBtn.onclick = excludeCurrent;

    var openSets = $("srsOpenSets");
    if (openSets) openSets.onclick = function () { view = "settings"; render(); };
    var doneHome = $("srsDoneHome");
    if (doneHome) doneHome.onclick = function () {
      if (window.RuApp && window.RuApp.openTab) window.RuApp.openTab("lessons");
    };

    // Settings inputs
    var npEl = $("srsNewPerDay");
    if (npEl) npEl.onchange = function () {
      var v = parseInt(npEl.value, 10);
      if (isNaN(v)) v = DEFAULT_NEW;
      v = Math.max(0, Math.min(20, v));
      npEl.value = v;
      S.settings.newPerDay = v;
      S.settings.updatedAt = Date.now();
      ensureSession(false);
      save();
      renderToday();
    };
    var rcEl = $("srsReviewCap");
    if (rcEl) rcEl.onchange = function () {
      var v = parseInt(rcEl.value, 10);
      if (isNaN(v)) v = DEFAULT_CAP;
      v = Math.max(1, Math.min(500, v));
      rcEl.value = v;
      S.settings.reviewCap = v;
      S.settings.updatedAt = Date.now();
      ensureSession(false);
      save();
      renderToday();
    };
    Array.prototype.forEach.call(document.querySelectorAll(".srs-theme-chk"), function (chk) {
      chk.onchange = function () {
        var th = chk.dataset.theme;
        if (chk.checked) delete S.settings.disabledThemes[th];
        else S.settings.disabledThemes[th] = true;
        S.settings.updatedAt = Date.now();
        ensureSession(false);
        save();
        renderToday();
      };
    });
    Array.prototype.forEach.call(document.querySelectorAll(".srs-cram-btn"), function (b) {
      b.onclick = function () { openCramConfirm(b.dataset.cramTheme); };
    });
    Array.prototype.forEach.call(document.querySelectorAll(".srs-restore-btn"), function (b) {
      b.onclick = function () { restoreWord(b.dataset.restore); };
    });
  }

  // Keyboard shortcuts when SRS review is active
  document.addEventListener("keydown", function (ev) {
    var area = $("srsArea");
    if (!area || area.classList.contains("hidden") || view !== "review" || cramTarget) return;
    if (/INPUT|TEXTAREA|SELECT/.test(document.activeElement && document.activeElement.tagName)) return;
    var ss = S.session;
    if (!ss || ss.i >= ss.items.length) return;
    if (!ss.flipped && (ev.key === " " || ev.key === "Enter")) {
      ev.preventDefault();
      S.session.flipped = true;
      save();
      render();
    } else if (ss.flipped) {
      if (ev.key === "1") gradeCurrent("again");
      else if (ev.key === "2") gradeCurrent("hard");
      else if (ev.key === "3" || ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); gradeCurrent("good"); }
      else if (ev.key === "4") gradeCurrent("easy");
    }
  });

  // Update Vocabulary tab's SRS cram button when theme changes
  function renderVocabCramBar() {
    var bar = $("vocabSrsBar");
    if (!bar) return;
    var sel = $("vtheme");
    var th = sel ? sel.value : "all";
    var sum = summaryForToday();
    var dueLabel = (sum.dueNow ? sum.dueNow + " due" : "") + (sum.dueNow && sum.newAvail ? " · " : "") + (sum.newAvail ? sum.newAvail + " new" : "");
    var cramBtn = "";
    if (th && th !== "all") {
      var n = unintroducedInTheme(th).length;
      if (n > 0) cramBtn = '<button type="button" class="sbtn" id="vocCramBtn">Study “' + esc(th) + '” in SRS (' + n + ')</button>';
    }
    bar.innerHTML =
      '<button type="button" class="sbtn" id="vocOpenSrsBtn">Spaced repetition' + (dueLabel ? ' (' + dueLabel + ')' : '') + ' →</button>' + cramBtn;
    var ob = $("vocOpenSrsBtn");
    if (ob) ob.onclick = function () { view = "review"; if (window.RuApp && window.RuApp.openTab) window.RuApp.openTab("srs"); };
    var cb = $("vocCramBtn");
    if (cb) cb.onclick = function () { openCramConfirm(th); };
  }

  // ---------- public API ----------
  load();
  window.RuSRS = {
    KEY: KEY,
    MKEY: MKEY,
    INT: INT,
    wordKey: wordKey,
    today: today,
    addDays: addDays,
    nextSchedule: nextSchedule,
    summary: summaryForToday,
    render: render,
    renderToday: renderToday,
    renderVocabCramBar: renderVocabCramBar,
    openCram: openCramConfirm,
    openSettings: function () { view = "settings"; if (window.RuApp && window.RuApp.openTab) window.RuApp.openTab("srs"); render(); },
    // Sync bridge (mirrors IslandsSync)
    state: function () { return clone(S); },
    withMeta: function () { return withMeta(S); },
    hasProgress: function () { return hasProgress(S); },
    merge: mergeState,
    apply: function (remote) {
      applying = true;
      S = normState(remote);
      var m = getMeta();
      if (remote && remote.updatedAt) m.updatedAt = Math.max(m.updatedAt || 0, remote.updatedAt);
      setMeta(m);
      save();
      applying = false;
      renderToday();
      renderVocabCramBar();
      render();
    },
    clearLocal: function () {
      applying = true;
      S = blank();
      try { localStorage.removeItem(KEY); localStorage.removeItem(MKEY); } catch (e) {}
      applying = false;
      renderToday();
      renderVocabCramBar();
    },
    onChange: function (fn) { saveHooks.push(fn); }
  };
  if (window.RuApp && window.RuApp.getWords && window.RuApp.getWords().length) { renderToday(); renderVocabCramBar(); }
  window.SrsDebug = {
    state: function () { return clone(S); },
    summary: summaryForToday,
    ensureSession: function () { return ensureSession(true); },
    setToday: function (d) { window.__srsToday = d; ensureSession(false); renderToday(); render(); },
    nextSchedule: nextSchedule,
    merge: mergeState
  };
})();
