"use client";

/**
 * Shared pieces for interactive diagrams in any guide, so they all look and behave the same: the
 * diagram colours, a frame with a readout and controls under the picture, sliders, a choice of
 * buttons, a button, and animation hooks. Styled by site/styles/diagrams.css.
 */

import {
  useEffect,
  useLayoutEffect,
  useRef,
  useState,
  type CSSProperties,
  type ReactNode,
} from "react";

/**
 * Diagram colours, in the order diagrams should use them. The keys are the old names; the values
 * are the warm diagram palette from DESIGN.md: blue draws in teal, orange in terracotta, green in
 * sage, purple in plum. Red ("fails", "not allowed") shares terracotta, so a diagram that uses red
 * draws its orange in ochre instead.
 */
export const COLORS = {
  blue: "var(--lkb-d-teal)",
  orange: "var(--lkb-d-terracotta)",
  green: "var(--lkb-d-sage)",
  purple: "var(--lkb-d-plum)",
  red: "var(--lkb-d-terracotta)",
  ochre: "var(--lkb-d-ochre)",
};

/** a number as it should be shown: a proper minus sign, and at most two decimal places */
export function format(n: number, places = 2) {
  const rounded = Number(n.toFixed(places));
  const text = String(Math.abs(rounded));
  return rounded < 0 ? `−${text}` : text;
}

/**
 * A diagram scales down as a whole on a narrow screen, which would leave its labels too small to
 * read. So each label in an svg is enlarged about its own centre, by as much as the picture shrank
 * (up to 1.6 times), keeping text near the size it has on a wide screen.
 */
function useReadableText() {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const box = ref.current;
    if (!box || typeof ResizeObserver === "undefined") return;
    const update = () => {
      for (const svg of box.querySelectorAll("svg")) {
        const drawn = svg.getBoundingClientRect().width;
        const width = svg.viewBox.baseVal?.width;
        if (!drawn || !width) continue;
        const scale = Math.min(1.6, Math.max(1, (0.8 * width) / drawn));
        svg.style.setProperty("--text-scale", String(scale));
      }
    };
    const observer = new ResizeObserver(update);
    observer.observe(box);
    update();
    return () => observer.disconnect();
  }, []);
  return ref;
}

/**
 * Keeps a readout from shrinking while somebody drags a control. A sentence that wraps onto one line
 * fewer would pull up everything below it, including the slider under the pointer. So the box keeps
 * the tallest height it has needed, and starts again only when its width changes.
 */
function useSteadyHeight() {
  const ref = useRef<HTMLDivElement>(null);
  const tallest = useRef({ width: 0, height: 0 });
  // after every render, before it is painted: measure the natural height and hold the largest
  useLayoutEffect(() => {
    const box = ref.current;
    if (!box) return;
    box.style.minHeight = "";
    const width = box.clientWidth;
    const height = box.offsetHeight;
    const seen = tallest.current;
    if (width !== seen.width) tallest.current = { width, height };
    else if (height > seen.height) seen.height = height;
    box.style.minHeight = `${tallest.current.height}px`;
  });
  return ref;
}

/**
 * A framed interactive figure: the picture, then an optional readout (the sentence saying what the picture currently shows, e.g. "2 < 5 becomes −4 > −10"), then a row of controls and an optional caption.
 */
export function Interactive({
  children,
  controls,
  readout,
  caption,
}: {
  children: ReactNode;
  controls?: ReactNode;
  readout?: ReactNode;
  caption?: string;
}) {
  const ref = useReadableText();
  const steady = useSteadyHeight();
  return (
    <figure className="lkb-interactive not-prose">
      <div
        ref={ref}
        className="[&_svg_text]:origin-center [&_svg_text]:[transform-box:fill-box] [&_svg_text]:[scale:var(--text-scale,1)]"
      >
        {children}
      </div>
      {readout && (
        <div ref={steady} className="lkb-readout" aria-live="polite">
          {readout}
        </div>
      )}
      {controls && <div className="lkb-controls">{controls}</div>}
      {caption && <figcaption className="lkb-figcaption">{caption}</figcaption>}
    </figure>
  );
}

export function Slider({
  label,
  value,
  onChange,
  min,
  max,
  step = 1,
  show = format,
}: {
  label: ReactNode;
  value: number;
  onChange: (value: number) => void;
  min: number;
  max: number;
  step?: number;
  /** how the current value is written next to the label */
  show?: (value: number) => string;
}) {
  return (
    <label className="lkb-slider">
      <span className="lkb-slider-head">
        <span>{label}</span>
        {/* a minimum width, so the slider beside it does not shift as the value gets longer or shorter */}
        <span className="lkb-slider-value">{show(value)}</span>
      </span>
      <input
        type="range"
        min={min}
        max={max}
        step={step}
        value={value}
        onChange={(e) => onChange(Number(e.target.value))}
        className="lkb-range"
        // how far along the track is filled, for the coloured part of the track
        style={
          {
            "--p": `${((value - min) / (max - min || 1)) * 100}%`,
          } as CSSProperties
        }
      />
    </label>
  );
}

/** a row of buttons where exactly one is chosen, e.g. add / subtract / multiply */
export function Choice<T extends string>({
  label,
  value,
  onChange,
  options,
}: {
  label?: ReactNode;
  value: T;
  onChange: (value: T) => void;
  options: { value: T; label: ReactNode }[];
}) {
  return (
    <div className="lkb-choice">
      {label && <span className="lkb-control-label">{label}</span>}
      <div className="lkb-choice-group" role="group">
        {options.map((option) => (
          <button
            key={option.value}
            type="button"
            aria-pressed={option.value === value}
            onClick={() => onChange(option.value)}
            className="lkb-toggle"
          >
            {option.label}
          </button>
        ))}
      </div>
    </div>
  );
}

export function Button({
  children,
  onClick,
  primary = false,
  disabled = false,
}: {
  children: ReactNode;
  onClick: () => void;
  primary?: boolean;
  disabled?: boolean;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      disabled={disabled}
      className="lkb-toggle"
      data-primary={primary || undefined}
    >
      {children}
    </button>
  );
}

function prefersReducedMotion() {
  return (
    typeof window !== "undefined" &&
    window.matchMedia?.("(prefers-reduced-motion: reduce)").matches
  );
}

const ease = (t: number) => (t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2);

/**
 * Animates from 0 to 1. `play()` runs it from the start, `reset()` returns to 0, and `progress`
 * is the eased position for drawing. With reduced motion it jumps straight to the end.
 */
export function useAnimation(duration = 1200) {
  const [progress, setProgress] = useState(0);
  const [playing, setPlaying] = useState(false);
  const frame = useRef<number | undefined>(undefined);

  useEffect(() => () => cancelAnimationFrame(frame.current ?? 0), []);

  function play() {
    cancelAnimationFrame(frame.current ?? 0);
    if (prefersReducedMotion()) {
      setProgress(1);
      return;
    }
    const start = performance.now();
    setPlaying(true);
    const tick = (now: number) => {
      const t = Math.min(1, (now - start) / duration);
      setProgress(ease(t));
      if (t < 1) frame.current = requestAnimationFrame(tick);
      else setPlaying(false);
    };
    frame.current = requestAnimationFrame(tick);
  }

  function reset() {
    cancelAnimationFrame(frame.current ?? 0);
    setPlaying(false);
    setProgress(0);
  }

  return { progress, playing, play, reset, done: progress === 1 };
}

/**
 * Follows `value` smoothly, so a picture glides to its new state when a slider moves instead of
 * jumping. With reduced motion it follows straight away.
 */
export function useSmooth(value: number, duration = 300) {
  const [shown, setShown] = useState(value);
  const current = useRef(value);
  useEffect(() => {
    if (prefersReducedMotion()) {
      current.current = value;
      setShown(value);
      return;
    }
    const from = current.current;
    const start = performance.now();
    let frame = 0;
    const tick = (now: number) => {
      const t = Math.min(1, (now - start) / duration);
      current.current = mix(from, value, ease(t));
      setShown(current.current);
      if (t < 1) frame = requestAnimationFrame(tick);
    };
    frame = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(frame);
  }, [value, duration]);
  return shown;
}

/** linear interpolation, for drawing a value part way through an animation */
export const mix = (from: number, to: number, t: number) =>
  from + (to - from) * t;
