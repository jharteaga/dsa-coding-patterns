import { useState } from 'react';
import { Link } from 'react-router-dom';
import { inline } from '../components/Prose';
import { byGroup, patterns, patternsById } from '../content/registry';
import { ROUTE } from '../content/route';
import Check from '../components/Check';
import HomeDemo from '../components/HomeDemo';
import { useApp, useT } from '../state';

export default function Home() {
  const { t, tx } = useT();
  const { visited, clearVisited } = useApp();
  const seen = (id: string) => visited.includes(id);
  // after the furthest route step already opened, the next unopened step; otherwise the first unopened one
  const lastSeen = Math.max(-1, ...ROUTE.map((id, i) => (seen(id) ? i : -1)));
  const nextId = ROUTE.find((id, i) => i > lastSeen && !seen(id)) ?? ROUTE.find((id) => !seen(id));
  const started = ROUTE.some(seen);
  const [q, setQ] = useState('');
  const [view, setView] = useState<'start' | 'all'>('start');
  const needle = q.trim().toLowerCase();
  // search matches both languages, so English terms still work in Spanish
  const match = (text: Parameters<typeof tx>[0]) =>
    typeof text === 'string' || !text ? (text ?? '').toLowerCase().includes(needle) : [text.en, text.es].some((s) => s.toLowerCase().includes(needle));
  const filtered = byGroup
    .map(([group, list]) => [
      group,
      list.filter(
        (p) => !needle || match(p.title) || match(p.tagline) || match(group) || match(t.groups[group as keyof typeof t.groups]) || p.cues.some(match) || p.problems.some((x) => match(x.title)),
      ),
    ] as const)
    .filter(([, list]) => list.length);
  const total = filtered.reduce((n, [, list]) => n + list.length, 0);
  const problems = patterns.reduce((n, p) => n + p.problems.length, 0);
  return (
    <div>
      <h1 className="text-3xl font-extrabold tracking-tight">{t.home.h1}</h1>
      <p className="mt-2 max-w-[60ch] leading-relaxed text-(--ink-2)">
        {inline(t.home.intro(patterns.length, problems))}
      </p>
      {!needle && (
        <Link
          to={nextId ? `/pattern/${nextId}` : '/quiz'}
          className="mt-5 inline-flex min-h-12 items-center rounded-lg bg-indigo-600 px-5 text-base font-bold text-white hover:bg-indigo-700 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-500"
        >
          {nextId ? `${started ? t.home.continueWith : t.home.startWith} ${tx(patternsById[nextId].title)}` : t.home.routeDoneBtn}
        </Link>
      )}
      <div className="mt-6 max-w-xl">
        <label htmlFor="home-search" className="sr-only">
          {t.home.search}
        </label>
        <div className="relative">
          <input
            id="home-search"
            type="search"
            value={q}
            onChange={(e) => setQ(e.target.value)}
            onKeyDown={(e) => e.key === 'Escape' && setQ('')}
            placeholder={t.home.search}
            autoComplete="off"
            enterKeyHint="search"
            aria-describedby="home-search-hint"
            className="w-full appearance-none rounded-lg border border-(--line) bg-(--surface) py-2 pr-11 pl-3 text-base text-(--ink) placeholder:text-(--ink-2) focus-visible:border-indigo-500 focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-indigo-500 sm:text-sm [&::-webkit-search-cancel-button]:hidden"
          />
          {q && (
            <button
              type="button"
              onClick={() => {
                setQ('');
                document.getElementById('home-search')?.focus();
              }}
              aria-label={t.home.clear}
              className="absolute inset-y-0 right-0 flex w-11 items-center justify-center rounded-r-lg text-(--ink-2) hover:text-(--ink) focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-indigo-500"
            >
              <svg width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
                <path d="M5 5l10 10M15 5L5 15" />
              </svg>
            </button>
          )}
        </div>
        <p id="home-search-hint" role="status" aria-live="polite" className="mt-1.5 text-xs text-(--ink-2)">
          {needle ? t.home.results(total) : t.home.searchHint}
        </p>
      </div>
      {needle && !total && (
        <div className="card mt-6 max-w-xl p-5">
          <p className="font-semibold">{t.home.noMatch(q.trim())}</p>
          <p className="mt-1 text-sm text-(--ink-2)">{t.home.noMatchTip}</p>
          <button
            type="button"
            onClick={() => setQ('')}
            className="mt-3 min-h-11 rounded-lg border border-(--line) px-4 text-sm font-medium hover:border-indigo-500 focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-indigo-500"
          >
            {t.home.clear}
          </button>
        </div>
      )}
      {!needle && (
        <div className="mt-6 inline-flex rounded-lg border border-(--line) p-0.5 lg:hidden" role="tablist" aria-label={t.home.tabsLabel}>
          {(['start', 'all'] as const).map((v) => (
            <button
              key={v}
              type="button"
              role="tab"
              id={`home-tab-${v}`}
              aria-selected={view === v}
              aria-controls={`home-panel-${v}`}
              tabIndex={view === v ? 0 : -1}
              onClick={() => setView(v)}
              onKeyDown={(e) => {
                if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
                  const next = v === 'start' ? 'all' : 'start';
                  setView(next);
                  document.getElementById(`home-tab-${next}`)?.focus();
                }
              }}
              className={`min-h-11 rounded-md px-4 text-sm font-bold focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-indigo-500 sm:min-h-9 ${view === v ? 'bg-indigo-600 text-white' : 'text-(--ink-2) hover:bg-(--surface)'}`}
            >
              {v === 'start' ? t.home.tabStart : `${t.home.tabAll} · ${patterns.length}`}
            </button>
          ))}
        </div>
      )}
      {!needle && (
        <div id="home-panel-start" role="tabpanel" aria-labelledby="home-tab-start" className={`mt-6 ${view === 'start' ? '' : 'hidden lg:block'}`}>
          <h2 className="text-lg font-bold">{t.home.routeTitle}</h2>
          <p className="mt-1 text-sm text-(--ink-2)">{t.home.routeHint}</p>
          <ol className="mt-3 max-w-2xl divide-y divide-(--line) rounded-xl border border-(--line) bg-(--surface)">
            {ROUTE.map((id, i) => {
              const p = patternsById[id];
              return (
                <li key={id}>
                  <Link to={`/pattern/${id}`} className="flex gap-4 p-4 hover:bg-(--page) focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-indigo-500">
                    <span aria-hidden="true" className="mono flex w-5 shrink-0 justify-end pt-0.5 text-sm font-bold text-indigo-600 dark:text-indigo-400">
                      {seen(id) ? <Check size={14} /> : i + 1}
                    </span>
                    <span className="min-w-0">
                      <span className="block font-bold">
                        {tx(p.title)}
                        {seen(id) && <span className="sr-only"> ({t.home.visited})</span>}
                      </span>
                      <span className="mt-0.5 block text-sm leading-snug text-(--ink-2)">{inline(tx(p.tagline))}</span>
                    </span>
                  </Link>
                </li>
              );
            })}
          </ol>
          <HomeDemo />
          <h2 className="mt-9 text-sm font-extrabold tracking-wider text-(--ink-2) uppercase">{t.home.alsoTitle}</h2>
          <div className="mt-2 flex max-w-2xl flex-col gap-1 text-sm font-medium sm:flex-row sm:flex-wrap sm:gap-x-6">
            <Link to="/big-o" className="flex min-h-11 items-center text-indigo-600 underline-offset-4 hover:underline dark:text-indigo-400">
              {t.home.bigO}
            </Link>
            <Link to="/quiz" className="flex min-h-11 items-center text-indigo-600 underline-offset-4 hover:underline dark:text-indigo-400">
              {t.home.quiz}
            </Link>
            {visited.length > 0 && (
              <button
                type="button"
                onClick={clearVisited}
                className="flex min-h-11 items-center text-left text-(--ink-2) underline-offset-4 hover:underline sm:ml-auto"
              >
                {t.home.clearVisited}
              </button>
            )}
            <button
              type="button"
              onClick={() => setView('all')}
              className="flex min-h-11 items-center text-left lg:hidden text-indigo-600 underline-offset-4 hover:underline dark:text-indigo-400"
            >
              {t.home.browseAll}
            </button>
          </div>
        </div>
      )}
      {(needle || view === 'all') && (
        <div id={needle ? undefined : 'home-panel-all'} role={needle ? undefined : 'tabpanel'} aria-labelledby={needle ? undefined : 'home-tab-all'} className={needle ? '' : 'lg:hidden'}>
      {filtered.map(([group, shown]) => {
        return (
          <section key={group} className="mt-7">
            <h2 className="flex items-center gap-2 text-sm font-extrabold tracking-wider text-amber-700 uppercase dark:text-amber-400">
              <span className="h-2.5 w-2.5 rounded-sm bg-amber-500" />
              {t.groups[group as keyof typeof t.groups]}
              <span className="font-medium tracking-normal text-(--ink-2) normal-case">· {t.home.count(shown.length)}</span>
            </h2>
            <div className="mt-2 grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
              {shown.map((p) => (
                <Link
                  key={p.id}
                  to={`/pattern/${p.id}`}
                  className="card flex flex-col p-4 transition hover:border-indigo-500 hover:shadow-sm focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-500"
                >
                  <h3 className="font-bold">{tx(p.title)}</h3>
                  <p className="mt-1 text-sm leading-snug text-(--ink-2)">{inline(tx(p.tagline))}</p>
                  {needle && p.problems.some((x) => match(x.title)) && (
                    <p className="mt-3 text-xs text-(--ink-2)">
                      <span className="font-semibold text-(--ink)">{t.home.matches}:</span> {p.problems.filter((x) => match(x.title)).map((x) => tx(x.title)).join(' · ')}
                    </p>
                  )}
                  <p className="mt-auto pt-3 text-xs text-(--ink-2)">{t.home.problemsMeta(p.problems.length, p.problems.filter((x) => x.demo).length)}</p>
                </Link>
              ))}
            </div>
          </section>
        );
      })}
        </div>
      )}
    </div>
  );
}
