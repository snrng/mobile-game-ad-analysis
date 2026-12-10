/*
 * library_pull.js
 *
 * Runs in the browser console (or a browser-automation javascript tool) on a
 * Meta Ad Library advertiser page. Turkish UI strings are used on purpose,
 * because the pages were pulled with the Turkish interface:
 *   "Daha fazlasını gör"                 = "See more" button
 *   "Kütüphane Kodu:"                    = "Library ID:"
 *   "<d> <Mon> <yyyy> tarihinde yayınlanmaya başladı" = "started running on ..."
 *   "birden fazla versiyon"              = "multiple versions"
 *   "<N> reklam bu kreatifi"             = "N ads use this creative"
 *   "Düşük gösterim sayısı"              = "low impression count"
 *
 * Page route used (replace PAGE_ID; one page per game):
 * https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US
 *   &media_type=video&search_type=page&view_all_page_id=PAGE_ID
 *   &sort_data[direction]=desc&sort_data[mode]=total_impressions
 *
 * How it was used on 2026-12-07:
 *   1. Navigate to the page, wait about 6 seconds.
 *   2. Run loadAll(). The browser tool stops a script after about 45 seconds,
 *      so long lists (Royal Kingdom, Word Tiles) needed several calls; each
 *      call clicks "See more" up to ~10 times.
 *   3. Run summarize(parseCards()) and copy the numbers into
 *      data/library_pull_2026-12-07.csv.
 *
 * NOTE: the 7 Dec run printed the summary only. Per-ad rows were not saved.
 * exportRows() below was added afterwards so a rerun can save them.
 */

const SINCE = '2026-11-07'; // "launched in the last 30 days" cut-off for a 7 Dec pull

const sleep = ms => new Promise(r => setTimeout(r, ms));

function findMoreButton() {
  const els = [...document.querySelectorAll('*')].filter(
    e => e.children.length <= 2 && (e.innerText || '').trim() === 'Daha fazlasını gör'
  );
  return els[els.length - 1];
}

function cardCount() {
  return document.body.innerText.split('Kütüphane Kodu: ').length - 1;
}

// Click "See more" up to `rounds` times; stops early if the count stops growing.
async function loadAll(rounds = 10, waitMs = 2000) {
  const log = [cardCount()];
  for (let i = 0; i < rounds; i++) {
    window.scrollTo(0, document.body.scrollHeight);
    await sleep(400);
    const b = findMoreButton();
    if (b) (b.closest('[role=button]') || b).click();
    await sleep(waitMs);
    log.push(cardCount());
    if (log.length > 3 && log[log.length - 1] === log[log.length - 3]) break;
  }
  return log;
}

const MONTHS = { Oca: 1, Şub: 2, Mar: 3, Nis: 4, May: 5, Haz: 6, Tem: 7, Ağu: 8, Eyl: 9, Eki: 10, Kas: 11, Ara: 12 };

function parseCards() {
  const parts = document.body.innerText.split('Kütüphane Kodu: ').slice(1);
  const seen = new Set();
  const rows = [];
  for (const p of parts) {
    const id = (p.match(/^(\d+)/) || [])[1];
    if (!id || seen.has(id)) continue;
    seen.add(id);
    const m = p.match(/(\d{1,2}) (\p{L}+) (\d{4}) tarihinde yayınlanmaya başladı/u);
    const start = m ? `${m[3]}-${String(MONTHS[m[2]]).padStart(2, '0')}-${m[1].padStart(2, '0')}` : null;
    const l = p.match(/0:00 \/ (\d+):(\d+)/);
    const secs = l ? +l[1] * 60 + +l[2] : null;
    const head = p.slice(0, 700);
    const g = head.match(/(\d+) reklam bu kreatifi/);
    rows.push({
      id,
      start,
      secs,
      multi: /birden fazla versiyon/.test(head),
      grouped: g ? +g[1] : 0,
      lowImpressions: /Düşük gösterim/.test(head.slice(0, 300)),
    });
  }
  return rows;
}

function summarize(rows) {
  const byMonth = {};
  rows.forEach(r => {
    const k = (r.start || '?').slice(0, 7);
    byMonth[k] = (byMonth[k] || 0) + 1;
  });
  const lens = {};
  rows.forEach(r => {
    const k = r.secs == null ? '?' : r.secs <= 35 ? 'le35' : r.secs <= 65 ? '36-65' : 'gt65';
    lens[k] = (lens[k] || 0) + 1;
  });
  return {
    headerCount: (document.body.innerText.match(/[~]?[\d.,]+ sonuç/) || [])[0],
    cardsLoaded: rows.length,
    startedSince: rows.filter(r => r.start && r.start >= SINCE).length,
    noStartDate: rows.filter(r => !r.start).length,
    oldestStart: rows.map(r => r.start).filter(Boolean).sort()[0],
    byMonth,
    multiVersion: rows.filter(r => r.multi).length,
    groupedCards: rows.filter(r => r.grouped).length,
    lengths: lens,
    lowImpressions: rows.filter(r => r.lowImpressions).length,
  };
}

// Added after the 7 Dec run: returns the per-ad rows as CSV text to copy out.
function exportRows(rows) {
  const head = 'library_id,start_date,length_sec,multi_version,ads_sharing_creative,low_impressions';
  return [head, ...rows.map(r => [r.id, r.start, r.secs, r.multi, r.grouped, r.lowImpressions].join(','))].join('\n');
}

// Example (top-level await works in the console and in the browser tool):
//   const log = await loadAll();
//   const rows = parseCards();
//   console.log(log, summarize(rows));
