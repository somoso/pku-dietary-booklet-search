import { useSyncExternalStore } from "react";

export const ROWS = 4;

const wide = matchMedia("(min-width: 1000px)");
const medium = matchMedia("(min-width: 641px)");

/** Foods per row: 2 on phones, 3 on tablets and never more than 4. */
export const useColumns = () =>
  useSyncExternalStore(
    (changed) => {
      wide.addEventListener("change", changed);
      medium.addEventListener("change", changed);
      return () => {
        wide.removeEventListener("change", changed);
        medium.removeEventListener("change", changed);
      };
    },
    () => (wide.matches ? 4 : medium.matches ? 3 : 2),
  );
