import { useDeferredValue, useEffect, useMemo, useRef, useState } from "react";
import { booklet, categories, foods, LIGHTS, photos, type Food, type Light } from "./data";
import { Pager } from "./Pager";
import { samePlace } from "./pageNumbers";
import { ROWS, useColumns } from "./paging";
import { search, type Filters } from "./search";
import { ThemeToggle } from "./ThemeToggle";
import { Disclaimer, hasAccepted, Welcome } from "./Welcome";

const ORDER: Light[] = ["red", "amber", "green"];
const byId = new Map(foods.map((f) => [f.id, f]));

interface UrlState extends Filters {
  food: string | null;
  page: number;
}

function readUrl(): UrlState {
  const p = new URLSearchParams(location.search);
  const light = p.get("light");
  const category = p.get("category");
  const food = p.get("food");
  return {
    q: p.get("q") ?? "",
    light: ORDER.includes(light as Light) ? (light as Light) : null,
    category: category && categories.includes(category) ? category : null,
    food: food && byId.has(food) ? food : null,
    page: Math.max(1, Math.floor(Number(p.get("page"))) || 1),
  };
}

function toUrl(state: UrlState) {
  const p = new URLSearchParams();
  for (const [k, v] of Object.entries(state)) if (v && !(k === "page" && v === 1)) p.set(k, String(v));
  const s = p.toString();
  return s ? `?${s}` : location.pathname;
}

/** Each light has its own shape, so colour is never the only signal. */
function LightIcon({ light }: { light: Light }) {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true" className="icon">
      {light === "red" && (
        <>
          <path d="M8 2h8l6 6v8l-6 6H8l-6-6V8z" fill="currentColor" />
          <path d="M7 12h10" className="cut" />
        </>
      )}
      {light === "amber" && (
        <>
          <path d="M12 2.5 23 21.5H1z" fill="currentColor" stroke="currentColor" strokeLinejoin="round" />
          <path d="M12 9v6M12 18.2v.1" className="cut" />
        </>
      )}
      {light === "green" && (
        <>
          <circle cx="12" cy="12" r="11" fill="currentColor" />
          <path d="m7 12.5 3.4 3.4L17 9" className="cut" />
        </>
      )}
    </svg>
  );
}

function FoodPhoto({ food, large }: { food: Food; large?: boolean }) {
  const photo = photos[food.id];
  if (!photo)
    return (
      <div className="photo empty" aria-hidden="true">
        {food.name.replace(/^Low protein /, "").charAt(0).toUpperCase()}
      </div>
    );
  return (
    <img className="photo" src={photo.src} alt="" width={640} height={480} loading={large ? "eager" : "lazy"} decoding="async" />
  );
}

function verdict(food: Food) {
  if (food.light === "red") return "Avoid";
  if (food.light === "green") return food.conditional ? "Exchange-free if label fits" : "Exchange-free";
  const x = food.exchange!;
  return x.type === "measured" ? `${x.amount} ${x.unit} = 1 exchange` : "Work out from label";
}

function Card({ food, via, onOpen }: { food: Food; via?: string; onOpen: () => void }) {
  return (
    <li>
      <button type="button" className={`card ${food.light}`} onClick={onOpen}>
        <FoodPhoto food={food} />
        <span className="card-text">
          <span className="card-name">{food.name}</span>
          {via && <span className="via">includes “{via}”</span>}
        </span>
        <span className="verdict">
          <LightIcon light={food.light} />
          {verdict(food)}
        </span>
      </button>
    </li>
  );
}

function ExchangePanel({ food }: { food: Food }) {
  if (food.light === "red")
    return <p className="answer"><strong>Avoid</strong> Too high in protein or phenylalanine.</p>;
  if (food.light === "green")
    return (
      <p className="answer">
        <strong>{food.conditional ? "Check, then go" : "Go"}</strong>
        {food.conditional ? "Exchange-free when it meets the condition below." : "Exchange-free. No need to weigh."}
      </p>
    );
  const x = food.exchange!;
  if (x.type === "measured")
    return (
      <p className="answer">
        <strong>{x.amount} {x.unit}</strong>
        = 1 exchange{x.state && `, ${x.state}`}
      </p>
    );
  return (
    <p className="answer">
      <strong>Check the label</strong>
      100 ÷ grams of protein per 100 g = grams for 1 exchange.
    </p>
  );
}

function Details({ food, onClose }: { food: Food; onClose: () => void }) {
  const ref = useRef<HTMLDialogElement>(null);
  const photo = photos[food.id];
  useEffect(() => {
    const d = ref.current!;
    d.showModal();
    return () => d.close();
  }, []);
  return (
    <dialog
      ref={ref}
      className={`details ${food.light}`}
      aria-labelledby="food-name"
      onCancel={(e) => { e.preventDefault(); onClose(); }}
      onClick={(e) => e.target === e.currentTarget && onClose()}
    >
      <div className="sheet">
        <button type="button" className="close" onClick={onClose} aria-label="Close">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19" /></svg>
        </button>
        <FoodPhoto food={food} large />
        <div className="sheet-body">
          <p className="tag"><LightIcon light={food.light} />{LIGHTS[food.light].label} list, {food.category.toLowerCase()}</p>
          <h2 id="food-name">{food.name}</h2>
          <ExchangePanel food={food} />
          {food.flag && <p className="flag"><strong>Unclear in the booklet.</strong> {food.flag}</p>}
          {food.notes.length > 0 && (
            <>
              <h3>Notes</h3>
              <ul className="notes">
                {food.notes.map((n) => (
                  <li key={n.text}>{n.text} <span className="page">Page {n.page}</span></li>
                ))}
              </ul>
            </>
          )}
          {food.aliases.length > 0 && <p className="small">Search terms: {food.aliases.join(", ")}</p>}
          <p className="small">
            From page {food.page} of the NSPKU booklet.
            {photo && (
              <>
                {" "}Stock photo for illustration only:{" "}
                <a href={photo.page} target="_blank" rel="noreferrer">{photo.title}</a> by {photo.author},{" "}
                {photo.licenseUrl
                  ? <a href={photo.licenseUrl} target="_blank" rel="noreferrer">{photo.license}</a>
                  : photo.license}
                , cropped and resized.
              </>
            )}
          </p>
        </div>
      </div>
    </dialog>
  );
}

export default function App() {
  const [state, setState] = useState(readUrl);
  const [accepted, setAccepted] = useState(hasAccepted);
  const results = useRef<HTMLDivElement>(null);
  const openedHere = useRef(false);

  useEffect(() => {
    const onPop = () => setState(readUrl());
    addEventListener("popstate", onPop);
    return () => removeEventListener("popstate", onPop);
  }, []);

  const filter = (change: Partial<Filters>) => {
    const next = { ...state, ...change, page: 1 };
    history.replaceState(null, "", toUrl(next));
    setState(next);
  };
  const open = (id: string) => {
    const next = { ...state, food: id };
    history.pushState(null, "", toUrl(next));
    openedHere.current = true;
    setState(next);
  };
  const close = () => {
    if (openedHere.current) {
      openedHere.current = false;
      history.back();
    } else {
      const next = { ...state, food: null };
      history.replaceState(null, "", toUrl(next));
      setState(next);
    }
  };

  const { light, category } = state;
  const q = useDeferredValue(state.q);
  const hits = useMemo(() => search(foods, { q, light, category }), [q, light, category]);
  const lightCounts = useMemo(() => {
    const all = search(foods, { q, light: null, category });
    return Object.fromEntries(ORDER.map((l) => [l, all.filter((h) => h.food.light === l).length]));
  }, [q, category]);
  const categoryCounts = useMemo(() => {
    const m = new Map<string, number>();
    for (const h of search(foods, { q, light, category: null }))
      m.set(h.food.category, (m.get(h.food.category) ?? 0) + 1);
    return m;
  }, [q, light]);

  const columns = useColumns();
  const size = columns * ROWS;
  const pages = Math.max(1, Math.ceil(hits.length / size));
  const page = Math.min(state.page, pages);
  const lastSize = useRef(size);
  useEffect(() => {
    if (lastSize.current === size) return;
    const next = { ...state, page: samePlace(state.page, lastSize.current, size) };
    lastSize.current = size;
    history.replaceState(null, "", toUrl(next));
    setState(next);
  }, [size]);
  const goTo = (n: number) => {
    const next = { ...state, page: n };
    history.pushState(null, "", toUrl(next));
    setState(next);
    results.current!.focus({ preventScroll: true });
    results.current!.scrollIntoView();
  };

  const food = state.food ? byId.get(state.food) : undefined;
  const filtered = state.q || light || category;
  const reset = () => filter({ q: "", light: null, category: null });

  return (
    <>
      <header>
        <div className="wrap">
          <ThemeToggle />
          <h1>Can I eat this on a PKU diet?</h1>
          <p>Look up {foods.length} foods from the NSPKU 2026 booklet, <strong>for people prescribed up to 15 g protein a day.</strong></p>
          <p><a href="#labels">Reading labels and counting exchanges</a></p>
          <form role="search" onSubmit={(e) => { e.preventDefault(); (document.activeElement as HTMLElement)?.blur(); }}>
            <label htmlFor="q" className="sr">Search for a food</label>
            <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" /><path d="m15.5 15.5 5 5" /></svg>
            <input id="q" type="search" placeholder="Search for a food, like broccoli" autoComplete="off" value={state.q} onChange={(e) => filter({ q: e.target.value })} />
          </form>
        </div>
      </header>

      <main>
        <div className="lights" role="group" aria-label="Filter by traffic light">
          {ORDER.map((l) => (
            <button key={l} type="button" className={`light ${l}`} aria-pressed={light === l} onClick={() => filter({ light: light === l ? null : l })}>
              <LightIcon light={l} />
              <span className="light-text"><strong>{LIGHTS[l].action}</strong><span>{LIGHTS[l].detail}</span></span>
              <span className="count">{lightCounts[l]}<span className="sr"> foods</span></span>
            </button>
          ))}
        </div>

        <div className="wrap">
          <div className="chips" role="group" aria-label="Filter by category">
            <button type="button" aria-pressed={!category} onClick={() => filter({ category: null })}>All categories</button>
            {categories.map((c) => {
              const n = categoryCounts.get(c) ?? 0;
              return (
                <button key={c} type="button" aria-pressed={category === c} disabled={!n && category !== c} onClick={() => filter({ category: category === c ? null : c })}>
                  {c} <span>{n}</span>
                </button>
              );
            })}
          </div>

          <div className="status" ref={results} tabIndex={-1}>
            <p aria-live="polite">{hits.length} {hits.length === 1 ? "food" : "foods"}{light && `, ${LIGHTS[light].label.toLowerCase()} only`}{category && `, in ${category.toLowerCase()}`}{pages > 1 && <span className="sr">, page {page} of {pages}</span>}</p>
            {filtered && <button type="button" className="link" onClick={reset}>Clear search and filters</button>}
          </div>

          {hits.length ? (
            <>
              <ul className="grid" style={{ gridTemplateColumns: `repeat(${columns}, 1fr)` }}>
                {hits.slice((page - 1) * size, page * size).map((h) => <Card key={h.food.id} food={h.food} via={h.via} onOpen={() => open(h.food.id)} />)}
              </ul>
              <Pager page={page} pages={pages} onPage={goTo} />
            </>
          ) : (
            <div className="none">
              <h2>No match in the booklet</h2>
              <p>That does not mean the food is safe or unsafe. Try another name{(light || category) && ", clear your filters"}, or check the ingredients and protein on the label. If you are unsure, ask your dietitian.</p>
              <button type="button" className="link" onClick={reset}>Clear search and filters</button>
            </div>
          )}
        </div>
      </main>

      <section className="guide" id="labels">
        <div className="wrap">
          <h2>Reading labels and counting exchanges</h2>
          {booklet.guidance.map((g) => (
            <section key={g.title}>
              <h3>{g.title}</h3>
              <p>{g.text}</p>
              <p className="page">{g.pages.length > 1 ? "Pages" : "Page"} {g.pages.join(", ")}</p>
            </section>
          ))}
        </div>
      </section>

      <footer>
        <div className="wrap">
          <Disclaimer />
          <details>
            <summary>Where this site differs from the printed booklet</summary>
            <p>The booklet has some layout slips. This is how each one was read.</p>
            <ul>
              {booklet.corrections.map((c) => (
                <li key={c.printed}><strong>Page {c.page}:</strong> {c.printed}. Shown here as: {c.shown}. {c.reason}</li>
              ))}
            </ul>
          </details>
        </div>
      </footer>

      {!accepted && <Welcome onAccept={() => setAccepted(true)} />}
      {accepted && food && <Details key={food.id} food={food} onClose={close} />}
    </>
  );
}
