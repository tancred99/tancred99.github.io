// Language Islands account sync (Firebase Auth + Firestore). Loaded as an ES module on islands.html.
// Signed out: does nothing except show "saved on this device only" (Islands stays localStorage-only).
// Signed in (sign-in happens on the main page; Firebase Auth persists on this origin):
//   loads users/{uid}/islands/progress, merges it with this device's progress, and saves changes
//   back (debounced). A subcollection doc is used because the current rules only allow the fixed
//   set of fields on users/{uid} itself (hasOnly), while owner-only subcollection docs are allowed.
const SDK = "https://www.gstatic.com/firebasejs/13.2.0/";
const KEY = "ruDrills.islands.v1", META = "ruDrills.islands.cloud.v1", MAINMETA = "ruDrills.cloud.v1";
const App = window.IslandsApp;
const cfg = window.RU_FIREBASE_CONFIG;
const el = document.getElementById("iSync");
let fb = null, auth = null, db = null, user = null;
let live = false, dirty = false, timer = null, gen = 0, ackGen = 0, pushing = null, retryTimer = null, retries = 0;

function lj(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
function sj(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
function meta() { return lj(META) || {}; }
function setMeta(m) { sj(META, Object.assign(meta(), m)); }
function esc(s) { return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }
function status(text, kind, link) {
  if (!el) return;
  el.innerHTML = text + (link ? ' · <a href="index.html">Sign in on the main page</a>' : "");
  el.className = "isync " + (kind || "");
}
function who() { return "👤 " + esc(user.displayName || user.email || "Signed in"); }
function ref() { return fb.doc(db, "users", user.uid, "islands", "progress"); }
function markDirty(d) { dirty = d; setMeta({ uid: user ? user.uid : meta().uid, dirty: d }); }

function schedule() {
  if (!user || !live) { if (user) markDirty(true); return; } // changed before the cloud load finished: merged later
  gen++; markDirty(true);
  status(who() + " · saving…", "");
  clearTimeout(timer); timer = setTimeout(push, 1500);
}
async function push() {
  clearTimeout(timer);
  if (!user || !live) return;
  if (pushing) { try { await pushing; } catch (e) {} if (!dirty) return; }
  const my = gen, uid = user.uid;
  const data = { v: 1, data: JSON.stringify(App.snapshot()), updatedAt: fb.serverTimestamp() };
  status(who() + " · saving…", "");
  const slow = setTimeout(() => { if (ackGen < my) status(who() + " · offline, saved on this device", "warn"); }, 4000);
  pushing = fb.setDoc(ref(), data);
  try {
    await pushing; clearTimeout(slow); pushing = null;
    if (!user || user.uid !== uid) return;
    ackGen = Math.max(ackGen, my);
    if (ackGen >= gen) { markDirty(false); retries = 0; status(who() + " · ✓ synced", "ok"); }
  } catch (e) {
    clearTimeout(slow); pushing = null;
    console.warn("Islands cloud save failed", e);
    status(who() + " · couldn't save to cloud, saved on this device", "bad");
    clearTimeout(retryTimer); retryTimer = setTimeout(push, Math.min(60000, 5000 * Math.pow(2, retries++)));
  }
}
function flush() { if (user && live && dirty) push(); }

async function loadCloud() {
  live = false;
  const m = meta(), main = lj(MAINMETA) || {};
  // Another account used this browser last (same check cloud.js does for the main progress):
  // don't mix its Islands progress into this account.
  const lastUid = m.uid || main.uid;
  if (lastUid && lastUid !== user.uid) { try { localStorage.removeItem(KEY); localStorage.removeItem("ruDrills.islands.syncmeta.v1"); } catch (e) {} App.apply({}); }
  status(who() + " · loading…", "");
  let snap;
  try { snap = await fb.getDoc(ref()); }
  catch (e) {
    console.warn("Islands cloud load failed", e);
    live = true; setMeta({ uid: user.uid, dirty: true });
    status(who() + " · offline, saved on this device", "warn");
    clearTimeout(retryTimer); retryTimer = setTimeout(() => { if (user && !live) loadCloud(); else if (user && dirty) { live = true; push(); } }, 15000);
    return;
  }
  // If the learner is mid-answer, wait until the card is done before swapping state in.
  while (App.busy()) await new Promise((r) => setTimeout(r, 1000));
  const local = App.snapshot();
  let merged, needPush = true;
  if (!snap.exists()) {
    merged = local; // first sync for this account: upload what this device has
  } else {
    let cloud = null;
    try { cloud = JSON.parse(snap.data().data); } catch (e) { cloud = null; }
    if (!cloud) merged = local;
    else {
      merged = App.merge(local, cloud);
      needPush = JSON.stringify(merged) !== JSON.stringify(cloud) || !!m.dirty && m.uid === user.uid;
      // also push if local changes happened while loading
      if (dirty && m.uid === user.uid) needPush = true;
    }
  }
  App.apply(merged);
  live = true; setMeta({ uid: user.uid });
  if (needPush || dirty) { gen++; markDirty(true); await push(); }
  else { markDirty(false); status(who() + (snap.metadata.fromCache ? " · offline copy" : " · ✓ synced"), snap.metadata.fromCache ? "warn" : "ok"); }
}

async function boot() {
  if (!App) return;
  status("· saved on this device only", "", true);
  if (!cfg) return;
  try {
    const [a, b, c] = await Promise.all([import(SDK + "firebase-app.js"), import(SDK + "firebase-auth.js"), import(SDK + "firebase-firestore.js")]);
    fb = Object.assign({}, a, b, c);
  } catch (e) { console.warn("SDK load failed", e); return; } // stays "saved on this device only"
  const app = fb.getApps().length ? fb.getApp() : fb.initializeApp(cfg);
  auth = fb.getAuth(app);
  try { db = fb.initializeFirestore(app, { localCache: fb.persistentLocalCache({ tabManager: fb.persistentMultipleTabManager() }) }); }
  catch (e) { db = fb.getFirestore(app); }
  const emu = new URLSearchParams(location.search).get("emu");
  if (emu && /^(localhost|127\.0\.0\.1)$/.test(location.hostname)) {
    fb.connectAuthEmulator(auth, "http://127.0.0.1:9099", { disableWarnings: true });
    fb.connectFirestoreEmulator(db, "127.0.0.1", 8080);
  }
  App.onChange(schedule);
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "hidden") flush(); });
  window.addEventListener("pagehide", flush);
  window.addEventListener("online", () => { if (user && dirty) { if (!live) loadCloud(); else push(); } });
  window.IslandsCloud = { get user() { return user; }, signedIn: () => !!user, push, flush, merge: App.merge };
  fb.onAuthStateChanged(auth, async (u) => {
    const was = user; user = u;
    if (u) { await loadCloud(); }
    else {
      live = false; clearTimeout(timer);
      // Signed out on the main page, which clears the main progress from this device too.
      if (was) { try { localStorage.removeItem(KEY); localStorage.removeItem(META); localStorage.removeItem("ruDrills.islands.syncmeta.v1"); } catch (e) {} App.apply({}); }
      status("· saved on this device only", "", true);
    }
  });
}
boot();
