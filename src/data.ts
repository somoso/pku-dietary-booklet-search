import foodsJson from "./data/foods.json";
import imagesJson from "./data/images.json";

export type Light = "red" | "amber" | "green";

export type Exchange =
  | { type: "measured"; amount: number; unit: "g" | "ml"; state: string | null }
  | { type: "label" };

export interface Food {
  id: string;
  name: string;
  light: Light;
  category: string;
  /** Present on every amber food, and only on amber foods. */
  exchange?: Exchange;
  notes: { text: string; page: number }[];
  aliases: string[];
  page: number;
  /** Green only if the product meets the condition in its notes. */
  conditional?: boolean;
  /** Our own remark where the booklet is unclear or contradicts itself. */
  flag?: string;
}

export interface Photo {
  src: string;
  title: string;
  author: string;
  license: string;
  licenseUrl: string;
  page: string;
}

interface Booklet {
  source: { title: string; publisher: string; edition: string; url: string; audience: string };
  foods: Food[];
  guidance: { title: string; text: string; pages: number[] }[];
  corrections: { page: number; printed: string; shown: string; reason: string }[];
}

export const booklet = foodsJson as Booklet;
export const foods = booklet.foods;
export const photos = imagesJson as Record<string, Photo>;
export const categories = [...new Set(foods.map((f) => f.category))].sort();

export const LIGHTS: Record<Light, { label: string; action: string; detail: string }> = {
  red: { label: "Red", action: "Avoid", detail: "Too high in protein" },
  amber: { label: "Amber", action: "Weigh", detail: "Count as exchanges" },
  green: { label: "Green", action: "Go", detail: "Exchange-free, no weighing" },
};
