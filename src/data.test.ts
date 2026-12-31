import { existsSync } from "node:fs";
import { describe, expect, it } from "vitest";
import raw from "../data/raw.json";
import { foods, photos } from "./data";
import { pageNumbers, samePlace } from "./pageNumbers";
import { search } from "./search";

describe("pages", () => {
  it("lists every page when there are few", () => {
    expect(pageNumbers(2, 3)).toEqual([1, 2, 3]);
    expect(pageNumbers(4, 7)).toEqual([1, 2, 3, 4, 5, 6, 7]);
  });

  it("shortens long lists around the current page", () => {
    expect(pageNumbers(1, 21)).toEqual([1, 2, 3, 4, 5, null, 21]);
    expect(pageNumbers(10, 21)).toEqual([1, null, 9, 10, 11, null, 21]);
    expect(pageNumbers(21, 21)).toEqual([1, null, 17, 18, 19, 20, 21]);
  });

  it("always links the current page, its neighbours and both ends", () => {
    for (let pages = 1; pages <= 41; pages++)
      for (let page = 1; page <= pages; page++) {
        const shown = pageNumbers(page, pages);
        for (const n of [1, page - 1, page, page + 1, pages]) if (n >= 1 && n <= pages) expect(shown).toContain(n);
      }
  });

  it("keeps the same foods in view when the page size changes", () => {
    expect(samePlace(1, 16, 8)).toBe(1);
    expect(samePlace(3, 16, 8)).toBe(5);
    expect(samePlace(5, 8, 16)).toBe(3);
  });
});

const food = (id: string) => foods.find((f) => f.id === id)!;
const names = (q: string) => search(foods, { q, light: null, category: null }).map((h) => h.food.name);

describe("food data", () => {
  it("gives every amber food an exchange, and no other food", () => {
    for (const f of foods) expect(!!f.exchange, f.id).toBe(f.light === "amber");
  });

  it("keeps every printed weight", () => {
    const printed = (raw as { page: number; amount?: number; unit?: string }[])
      .filter((r) => r.amount).map((r) => `${r.page} ${r.amount} ${r.unit}`).sort();
    const shown = foods.flatMap((f) =>
      f.exchange?.type === "measured" && (f.page === 10 || f.page === 11)
        ? [`${f.page} ${f.exchange.amount} ${f.exchange.unit}`] : []).sort();
    expect(shown).toEqual(printed);
  });

  it("does not confuse foods the booklet splits over two lines", () => {
    expect(food("chestnuts").light).toBe("amber");
    expect(food("water-chestnuts").light).toBe("green");
    expect(food("asparagus").light).toBe("amber");
    expect(food("white-asparagus").light).toBe("green");
    expect(food("fruit-crisps").light).toBe("amber");
  });

  it("explains every conditional green food", () => {
    for (const f of foods.filter((f) => f.conditional)) expect(f.notes.length, f.id).toBeGreaterThan(0);
  });

  it("has a file and a credit for every photo", () => {
    for (const [id, p] of Object.entries(photos)) {
      expect(food(id), id).toBeTruthy();
      expect(existsSync(`public${p.src}`), p.src).toBe(true);
      expect(p.author && p.license && p.page, id).toBeTruthy();
    }
  });
});

describe("search", () => {
  it("puts the closest name first", () => {
    expect(names("spinach")[0]).toBe("Spinach");
    expect(names("bread")[0]).toBe("Bread");
  });
  it("knows other names, plurals and accents", () => {
    expect(names("eggplant")).toEqual(["Aubergine"]);
    expect(names("strawberry")).toEqual(["Strawberries"]);
    expect(names("potato").length).toBeGreaterThan(5);
    expect(names("creme fraiche")).toEqual(["Sour cream or crème fraîche"]);
    expect(names("cows milk")[0]).toBe("Cow’s milk");
  });
  it("combines filters and copes with no match", () => {
    expect(search(foods, { q: "", light: "red", category: "Fruit" }).map((h) => h.food.id)).toEqual(["goji-berries"]);
    expect(names("zzz")).toEqual([]);
  });
});
