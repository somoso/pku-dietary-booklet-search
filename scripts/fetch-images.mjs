#!/usr/bin/env node
/**
 * Downloads one photo per food from Wikimedia Commons.
 *
 *   npm run images              fetch whatever is missing
 *   npm run images -- figs kale refetch these foods
 *
 * data/image-titles.json maps each food to a Wikipedia article, whose lead
 * image is used, or to an exact Commons file ("File:Name.jpg"). An empty string
 * means no photo. Only freely licensed bitmaps are accepted. Photos are saved
 * to public/images/foods and credits to src/data/images.json.
 */
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { existsSync } from "node:fs";
import sharp from "sharp";

const UA = "food-photo-fetcher/1.0";
const DIR = "public/images/foods";
const CREDITS = "src/data/images.json";
const FREE = /^(cc0|cc[ -]by([ -]sa)?\b|public domain|pd\b|no restrictions|attribution|fal\b|gfdl)/i;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// Foods the automatic crop cuts off: which part of the photo to keep.
const CROP = { "banana-blossom": "bottom" };

const paused = new Map(); // host -> time it asked us to come back

async function get(url, tries = 10) {
  const { host } = new URL(url);
  if (paused.get(host) > Date.now()) throw new Error(`${host} asked us to wait, run again later`);
  for (let i = 1; ; i++) {
    const r = await fetch(url, { headers: { "User-Agent": UA } });
    if (r.ok) return r;
    if (i === tries || (r.status !== 429 && r.status < 500)) throw new Error(`${r.status} ${url}`);
    const seconds = Math.max(Number(r.headers.get("retry-after")) + 1, 2 * i);
    console.log(`  ${r.status} from ${host}, wait ${seconds}s`);
    if (seconds > 90) {
      paused.set(host, Date.now() + seconds * 1000);
      throw new Error(`${host} asked for a ${seconds}s wait, run again later`);
    }
    await sleep(seconds * 1000);
  }
}
const api = async (host, params) =>
  (await get(`https://${host}/w/api.php?${new URLSearchParams({ action: "query", format: "json", formatversion: "2", ...params })}`)).json();
const plain = (html = "") =>
  html.replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#0?39;/g, "'").replace(/&nbsp;/g, " ").replace(/\s+/g, " ").trim();

const CACHE = "node_modules/.cache/photo-lookups.json";
await mkdir("node_modules/.cache", { recursive: true });
const cache = existsSync(CACHE) ? JSON.parse(await readFile(CACHE, "utf8")) : {};
const chunks = (list, n) => Array.from({ length: Math.ceil(list.length / n) }, (_, i) => list.slice(i * n, i * n + n));

/** Look up many titles at once. Returns a function from title to page. */
async function lookup(host, titles, params) {
  const moved = new Map(), pages = new Map();
  for (const batch of chunks([...new Set(titles)], 50)) {
    const key = JSON.stringify([host, batch, params]);
    const { query } = (cache[key] ??= await api(host, { titles: batch.join("|"), ...params }));
    await writeFile(CACHE, JSON.stringify(cache));
    for (const m of [...(query.normalized ?? []), ...(query.redirects ?? [])]) moved.set(m.from, m.to);
    for (const p of query.pages) pages.set(p.title, p);
  }
  return (title) => {
    for (let i = 0; moved.has(title) && i < 5; i++) title = moved.get(title);
    return pages.get(title);
  };
}

function describe(file, page) {
  const info = page?.imageinfo?.[0];
  if (!info) throw new Error(`${file} is not on Commons`);
  if (!/jpeg|png|webp|tiff/.test(info.mime)) throw new Error(`${file} is ${info.mime}`);
  const meta = info.extmetadata;
  const license = plain(meta.LicenseShortName?.value);
  if (!FREE.test(license)) throw new Error(`${file} has licence "${license}"`);
  return {
    url: info.thumburl ?? info.url,
    credit: {
      title: file.slice(5).replace(/_/g, " ").replace(/\.\w+$/, ""),
      author: plain(meta.Artist?.value).slice(0, 120) || "Unknown author",
      license, licenseUrl: meta.LicenseUrl?.value ?? "", page: info.descriptionurl,
    },
  };
}

const titles = JSON.parse(await readFile("data/image-titles.json", "utf8"));
const credits = JSON.parse(await readFile(CREDITS, "utf8"));
const only = process.argv.slice(2);
for (const id of only) if (!(id in titles)) throw new Error(`unknown food: ${id}`);
await mkdir(DIR, { recursive: true });

for (const id of Object.keys(credits)) if (!titles[id]) delete credits[id];
const wanted = Object.entries(titles).filter(([id, title]) =>
  title && (only.length ? only.includes(id) : !credits[id] || !existsSync(`${DIR}/${id}.webp`)));

const article = await lookup("en.wikipedia.org", wanted.map(([, t]) => t).filter((t) => !t.startsWith("File:")),
  { redirects: "1", prop: "pageimages", piprop: "name", pilicense: "free", pilimit: "50" });
const files = new Map(wanted.map(([id, t]) => {
  const image = article(t)?.pageimage;
  return [id, t.startsWith("File:") ? t : image && `File:${image.replace(/_/g, " ")}`];
}));
const atWidth = (width, names) => lookup("commons.wikimedia.org", names, {
  prop: "imageinfo", iiprop: "url|mime|extmetadata", iiurlwidth: width,
  iiextmetadatafilter: "Artist|LicenseShortName|LicenseUrl",
});
const wide = await atWidth("960", [...files.values()].filter(Boolean));
// Photos narrower than 960px come back as the original file, whose host blocks
// scripts for ten minutes at a time. Ask for a 500px thumbnail of those instead.
const isOriginal = (page) => /\/\/upload\./.test(page?.imageinfo?.[0]?.thumburl ?? page?.imageinfo?.[0]?.url ?? "");
const narrow = await atWidth("500", [...files.values()].filter((f) => f && isOriginal(wide(f))));
const onCommons = (file) => narrow(file) ?? wide(file);

const failed = [];
const downloads = new Map(); // several foods can share one photo
const save = () =>
  writeFile(CREDITS, JSON.stringify(Object.fromEntries(Object.entries(credits).sort()), null, 2) + "\n");
// One at a time, with a pause: Wikimedia limits clients that go faster.
for (const [id, file] of files) {
  try {
    if (!file) throw new Error(`no free lead image for "${titles[id]}"`);
    const { url, credit } = describe(file, onCommons(file));
    if (!downloads.has(url)) {
      downloads.set(url, Buffer.from(await (await get(url)).arrayBuffer()));
      await sleep(400);
    }
    const bytes = downloads.get(url);
    await sharp(bytes).rotate().resize(640, 480, { fit: "cover", position: CROP[id] ?? "attention" }).webp({ quality: 74 }).toFile(`${DIR}/${id}.webp`);
    credits[id] = { src: `/images/foods/${id}.webp`, ...credit };
    await save();
    console.log(id);
  } catch (e) {
    failed.push(`${id}: ${e.message}`);
  }
}
await save();
console.log(`\n${Object.keys(credits).length} photos, ${failed.length} failed`);
if (failed.length) console.log(failed.join("\n"));
