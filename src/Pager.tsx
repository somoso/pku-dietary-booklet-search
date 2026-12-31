import { pageNumbers } from "./pageNumbers";

export function Pager({ page, pages, onPage }: { page: number; pages: number; onPage: (n: number) => void }) {
  if (pages < 2) return null;
  return (
    <nav className="pager" aria-label="Pages of foods">
      <button type="button" disabled={page === 1} onClick={() => onPage(page - 1)}>Previous</button>
      <span className="page-of">Page {page} of {pages}</span>
      <ol>
        {pageNumbers(page, pages).map((n, i) => (
          <li key={n ?? `gap${i}`}>
            {n ? <button type="button" aria-label={`Page ${n}`} aria-current={n === page ? "page" : undefined} onClick={() => onPage(n)}>{n}</button> : "…"}
          </li>
        ))}
      </ol>
      <button type="button" disabled={page === pages} onClick={() => onPage(page + 1)}>Next</button>
    </nav>
  );
}
