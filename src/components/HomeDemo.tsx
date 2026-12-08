import { useEffect, useMemo, useState } from 'react';
import { problemsById } from '../content/registry';
import { useT } from '../state';
import type { Frame } from '../types';
import { ViewRenderer } from '../viz/Views';
import { inline, KindBadge } from './Prose';

const TICK_MS = 900;
const HOLD_TICKS = 2;

/** The product's proof on the front door: the real brute-force and two-pointer traces of "pair with target sum", side by side, same input. */
export default function HomeDemo() {
  const { t, tx } = useT();
  const problem = problemsById['pair-sum'];
  const panels = useMemo(() => {
    const demo = problem?.demo;
    if (!demo) return [];
    try {
      const args = demo.inputs.map((i) => JSON.parse(i.value));
      return (['brute', 'two'] as const)
        .filter((id) => demo.traces[id])
        .map((id) => ({ approach: problem.approaches.find((a) => a.id === id)!, frames: demo.traces[id](...structuredClone(args)) as Frame[] }));
    } catch {
      return [];
    }
  }, [problem]);

  const total = Math.max(1, ...panels.map((p) => p.frames.length));
  const [i, setI] = useState(0);
  // motion is opt-in for people who asked for less of it
  const [playing, setPlaying] = useState(() => !window.matchMedia('(prefers-reduced-motion: reduce)').matches);

  useEffect(() => {
    if (!playing) return;
    const id = setTimeout(() => setI((n) => (n >= total - 1 + HOLD_TICKS ? 0 : n + 1)), TICK_MS);
    return () => clearTimeout(id);
  }, [playing, i, total]);

  if (!panels.length) return null;
  const btn = 'min-h-11 rounded-md border border-(--line) bg-(--surface) px-3 text-sm font-medium hover:bg-(--page) focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-indigo-500';
  const at = Math.min(i, total - 1);
  const summary = panels.map((p) => `${tx(p.approach.label)}: ${p.frames.length}`).join('. ');

  return (
    <section className="mt-9 max-w-4xl" aria-labelledby="home-demo-title">
      <h2 id="home-demo-title" className="text-lg font-bold">
        {t.home.demoTitle}
      </h2>
      <p className="mt-1 text-sm text-(--ink-2)">{t.home.demoHint}</p>
      <p className="sr-only">
        {t.home.demoSummary}: {summary}
      </p>
      <div className="mt-3 grid gap-3 sm:grid-cols-2" aria-hidden="true">
        {panels.map(({ approach, frames }) => {
          const done = at >= frames.length - 1;
          const f = frames[Math.min(at, frames.length - 1)];
          return (
            <div key={approach.id} className="card min-w-0 p-3">
              <div className="flex flex-wrap items-center gap-2">
                <KindBadge kind={approach.kind} />
                <span className="text-sm font-semibold">{tx(approach.label)}</span>
              </div>
              <div className="mt-3 space-y-3">
                {f.views.map((v, k) => (
                  <ViewRenderer key={k} view={v} />
                ))}
              </div>
              <p className="prose-p mt-3 min-h-16 rounded-md bg-indigo-50 px-3 py-2 text-sm leading-snug dark:bg-indigo-500/15">{inline(tx(f.caption))}</p>
              <p className="mono mt-2 text-xs text-(--ink-2)">{done ? t.player.finished(frames.length) : t.player.counter(at + 1, frames.length)}</p>
            </div>
          );
        })}
      </div>
      <div className="mt-3 flex flex-wrap gap-2">
        <button type="button" className={btn} onClick={() => setPlaying((p) => !p)}>
          {playing ? t.player.pause : t.player.play}
        </button>
        <button
          type="button"
          className={btn}
          onClick={() => {
            setPlaying(false);
            setI((n) => (n >= total - 1 ? 0 : n + 1));
          }}
        >
          {t.player.step}
        </button>
      </div>
    </section>
  );
}
