import { useEffect, useRef, useState } from "react";
import { booklet } from "./data";

export function Disclaimer() {
  return (
    <>
      <p><strong>This is an unofficial guide, not medical advice.</strong> It is not produced or checked by NSPKU. Always follow your own dietitian’s advice, and check product labels.</p>
      <p>Food information comes from the {booklet.source.publisher} {booklet.source.title}, {booklet.source.edition} edition, copyright NSPKU. <a href={booklet.source.url}>Visit nspku.org</a>.</p>
    </>
  );
}

// Change the value to ask everyone again, for example if the wording changes.
const CONSENT = ["disclaimer-accepted", "1"] as const;

export function hasAccepted() {
  try {
    return localStorage.getItem(CONSENT[0]) === CONSENT[1];
  } catch {
    return false; // storage is blocked, so ask on every visit
  }
}

export function Welcome({ onAccept }: { onAccept: () => void }) {
  const ref = useRef<HTMLDialogElement>(null);
  const heading = useRef<HTMLHeadingElement>(null);
  const [stuck, setStuck] = useState(false);
  const show = () => {
    if (ref.current && !ref.current.open) {
      ref.current.showModal();
      heading.current!.focus();
    }
  };
  useEffect(() => {
    show();
    const d = ref.current!;
    return () => d.close();
  }, []);
  const accept = () => {
    try {
      localStorage.setItem(...CONSENT);
    } catch { /* storage is blocked: accept for this visit only */ }
    onAccept();
  };
  const reject = () => {
    history.back();
    // Still here a moment later means there was no page to go back to.
    setTimeout(() => setStuck(true), 600);
  };
  return (
    // Browsers can close a dialog on Escape, so open it again until there is an answer.
    <dialog ref={ref} className="welcome" aria-labelledby="welcome-title" onCancel={(e) => e.preventDefault()} onClose={show}>
      <h2 id="welcome-title" ref={heading} tabIndex={-1}>Before you start</h2>
      <Disclaimer />
      <div className="welcome-actions">
        <button type="button" className="accept" onClick={accept}>I understand and accept</button>
        <button type="button" className="reject" onClick={reject}>Reject and go back</button>
      </div>
      <p className="small" role="status">
        {stuck ? "There is no earlier page to go back to. You can close this tab." : "If you accept, this browser will remember your choice."}
      </p>
    </dialog>
  );
}
