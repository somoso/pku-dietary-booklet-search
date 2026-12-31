import type { Food, Light } from "./data";

export interface Filters {
  q: string;
  light: Light | null;
  category: string | null;
}

export interface Hit {
  food: Food;
  /** The alternative name that matched, when the food's own name did not. */
  via?: string;
}

export const normalise = (s: string) =>
  s
    .normalize("NFKD")
    .replace(/[\u0300-\u036f’']/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, " ")
    .trim();

/** "berries" and "berry", "potatoes" and "potato" should find each other. */
const stem = (w: string) =>
  w.length > 4 && w.endsWith("ies") ? w.slice(0, -3)
  : w.length > 4 && w.endsWith("oes") ? w.slice(0, -2)
  : w.length > 3 && w.endsWith("s") && !w.endsWith("ss") ? w.slice(0, -1)
  : w.length > 4 && w.endsWith("y") ? w.slice(0, -1)
  : w;

const matches = (text: string, terms: string[]) => {
  const words = normalise(text).split(" ");
  return terms.every((t) => words.some((w) => w.startsWith(t)));
};

function rank(food: Food, query: string, terms: string[]): { score: number; via?: string } | null {
  const name = normalise(food.name);
  if (name === query) return { score: 0 };
  if (matches(food.name, terms)) return { score: name.startsWith(terms[0]) ? 1 : 2 };
  const via = food.aliases.find((a) => matches(a, terms));
  if (via) return { score: normalise(via) === query ? 1 : 3, via };
  if (matches([food.name, ...food.aliases, food.category].join(" "), terms)) return { score: 4 };
  if (matches(food.notes.map((n) => n.text).join(" "), terms)) return { score: 5 };
  return null;
}

export function search(foods: Food[], { q, light, category }: Filters): Hit[] {
  const pool = foods.filter(
    (f) => (!light || f.light === light) && (!category || f.category === category),
  );
  const query = normalise(q);
  if (!query) return pool.map((food) => ({ food }));

  const terms = query.split(" ").map(stem);
  const hits = pool.flatMap((food) => {
    const r = rank(food, query, terms);
    return r ? [{ food, ...r }] : [];
  });
  // Mentions in notes are only worth showing when nothing matches by name.
  const strong = hits.filter((h) => h.score < 5);
  return (strong.length ? strong : hits)
    .sort((a, b) => a.score - b.score || a.food.name.localeCompare(b.food.name))
    .map(({ food, via }) => ({ food, via }));
}
