/** The page links to show: first, last and those around the current one. Null marks a gap. */
export function pageNumbers(page: number, pages: number): (number | null)[] {
  const near = Math.min(Math.max(page, 4), Math.max(pages - 3, 1));
  const from = pages <= 7 ? 1 : near - 1;
  const to = pages <= 7 ? pages : near + 1;
  const out: (number | null)[] = [];
  let last = 0;
  for (let n = 1; n <= pages; n++) {
    const atStart = page < 4 && n <= 5;
    const atEnd = page > pages - 3 && n > pages - 5;
    if (n !== 1 && n !== pages && !(n >= from && n <= to) && !atStart && !atEnd) continue;
    if (n - last > 1) out.push(null);
    out.push(n);
    last = n;
  }
  return out;
}

/** The page that still shows the same first food after the page size changes. */
export const samePlace = (page: number, oldSize: number, newSize: number) =>
  Math.floor(((page - 1) * oldSize) / newSize) + 1;
