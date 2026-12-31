import { useState } from "react";

type Choice = "auto" | "light" | "dark";

declare global {
  interface Window {
    /** Set up by public/theme.js. */
    siteTheme?: { get(): Choice; set(choice: Choice): void };
  }
}

const OPTIONS: { value: Choice; label: string; icon: string }[] = [
  { value: "auto", label: "Browser default", icon: "M3 4h18v12H3zM8 20.5h8M12 16v4.5" },
  { value: "light", label: "Light mode", icon: "M12 7.5a4.5 4.5 0 1 0 0 9 4.5 4.5 0 0 0 0-9ZM12 1.5v2M12 20.5v2M1.5 12h2M20.5 12h2M4.6 4.6 6 6M18 18l1.4 1.4M4.6 19.4 6 18M18 6l1.4-1.4" },
  { value: "dark", label: "Dark mode", icon: "M20.5 14.5A9 9 0 0 1 9.5 3.5a9 9 0 1 0 11 11Z" },
];

export function ThemeToggle() {
  const [choice, setChoice] = useState<Choice>(() => window.siteTheme?.get() ?? "auto");
  return (
    <fieldset className="theme">
      <legend className="sr">Colour theme</legend>
      {OPTIONS.map((o) => (
        <label key={o.value} title={o.label}>
          <input
            type="radio"
            name="theme"
            className="sr"
            aria-label={o.label}
            checked={choice === o.value}
            onChange={() => { window.siteTheme?.set(o.value); setChoice(o.value); }}
          />
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d={o.icon} /></svg>
        </label>
      ))}
    </fieldset>
  );
}
