import { existsSync } from "node:fs";
import { describe, expect, it } from "vitest";
import raw from "../data/raw.json";
import { foods, photos } from "./data";
import { search } from "./search";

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
