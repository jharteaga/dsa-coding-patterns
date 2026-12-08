import { useEffect } from 'react';
import { Link, useParams } from 'react-router-dom';
import { RegionCode } from '../components/Code';
import { DifficultyPill, ProblemView } from '../components/ProblemView';
import { inline, Paras } from '../components/Prose';
import { patterns, patternsById } from '../content/registry';
import { ROUTE } from '../content/route';
import { useApp, useT } from '../state';

export default function PatternPage() {
  const { t, tx } = useT();
  const { markVisited } = useApp();
  const { patternId = '', problemId } = useParams();
  useEffect(() => {
    if (patternsById[patternId]) markVisited(patternId);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [patternId]);
  const pattern = patternsById[patternId];
  if (!pattern) return <p>{t.pattern.notFound}</p>;
  const problem = pattern.problems.find((p) => p.id === problemId) ?? pattern.problems[0];
  const idx = patterns.indexOf(pattern);
  const prev = patterns[idx - 1];
  const next = patterns[idx + 1];
  // on the suggested route, "previous" and "next" follow the route, not the catalogue order
  const step = ROUTE.indexOf(pattern.id);
  const routePrev = step > 0 ? patternsById[ROUTE[step - 1]] : undefined;
  const routeNext = step >= 0 && step < ROUTE.length - 1 ? patternsById[ROUTE[step + 1]] : undefined;
  const navLink = 'card flex flex-col gap-0.5 px-4 py-3 hover:border-indigo-500 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-500';
  const caption = 'text-xs font-medium text-(--ink-2)';
  return (
    <article className="max-w-[1150px]">
      {step >= 0 && <div className="mb-2 text-sm font-semibold text-indigo-600 dark:text-indigo-400">{t.pattern.routeStep(step + 1, ROUTE.length)}</div>}
      <div className="text-xs font-extrabold tracking-wider text-amber-700 uppercase dark:text-amber-400">{t.groups[pattern.group as keyof typeof t.groups]}</div>
      <h1 className="mt-1 text-3xl font-extrabold tracking-tight">{tx(pattern.title)}</h1>
      <p className="mt-1 text-lg text-(--ink-2)">{inline(tx(pattern.tagline))}</p>

      <div className="mt-5 grid gap-4 lg:grid-cols-5">
        <div className="card p-4 lg:col-span-2">
          <h2 className="minor-h text-sm font-bold tracking-wide uppercase">{t.pattern.spot}</h2>
          <p className="mt-1 text-xs text-(--ink-2)">{t.pattern.spotHint}</p>
          <ul className="prose-p mt-2 space-y-1.5 text-sm">
            {pattern.cues.map((c, i) => (
              <li key={i} className="flex gap-2">
                <span className="text-indigo-500">▸</span>
                <span>{inline(tx(c))}</span>
              </li>
            ))}
          </ul>
        </div>
        <div className="card p-4 lg:col-span-3">
          <h2 className="minor-h text-sm font-bold tracking-wide uppercase">{t.pattern.model}</h2>
          <Paras items={pattern.model} className="mt-2 text-[15px]" />
        </div>
      </div>

      {pattern.template && (
        <div className="mt-4">
          <h2 className="minor-h text-sm font-bold tracking-wide uppercase">{t.pattern.template}</h2>
          <pre className="card mono mt-2 overflow-x-auto p-3 text-[12.5px] leading-relaxed">{pattern.template}</pre>
        </div>
      )}
      {pattern.helper && (
        <details className="mt-3">
          <summary className="cursor-pointer text-sm font-semibold text-indigo-600 dark:text-indigo-400">{tx(pattern.helper.title)}</summary>
          <div className="mt-2">
            <RegionCode code={pattern.helper.code} region={pattern.helper.region} />
          </div>
        </details>
      )}

      {pattern.related && (
        <p className="mt-3 text-sm text-(--ink-2)">
          {t.pattern.related}{' '}
          {pattern.related.filter((id) => patternsById[id]).map((id, k) => (
            <span key={id}>
              {k > 0 && ' · '}
              <Link to={`/pattern/${id}`} className="font-semibold text-indigo-600 underline dark:text-indigo-400">
                {tx(patternsById[id].title)}
              </Link>
            </span>
          ))}
        </p>
      )}

      <div className="mt-8 flex flex-wrap gap-2 border-b border-(--line)">
        {pattern.problems.map((p, k) => (
          <Link
            key={p.id}
            to={`/pattern/${pattern.id}/${p.id}`}
            replace
            className={`-mb-px inline-flex items-center gap-2 rounded-t-lg border border-b-0 px-3 py-2 text-sm font-semibold ${
              p === problem ? 'border-(--line) bg-(--surface) text-indigo-600 dark:text-indigo-400' : 'border-transparent text-(--ink-2) hover:text-(--ink)'
            }`}
          >
            {k + 1}. {tx(p.title)}
            <DifficultyPill difficulty={p.difficulty} small />
          </Link>
        ))}
      </div>
      <div className="pt-5">
        <ProblemView key={problem.id} problem={problem} />
      </div>

      {step >= 0 ? (
        <nav className="mt-12" aria-label={t.pattern.routeStep(step + 1, ROUTE.length)}>
          <div className="flex flex-col justify-between gap-3 text-sm sm:flex-row">
            {routePrev ? (
              <Link to={`/pattern/${routePrev.id}`} className={navLink}>
                <span className={caption}>← {t.pattern.routePrev}</span>
                <span className="font-bold">{tx(routePrev.title)}</span>
              </Link>
            ) : (
              <span />
            )}
            {routeNext ? (
              <Link to={`/pattern/${routeNext.id}`} className={`${navLink} sm:text-right`}>
                <span className={caption}>{t.pattern.routeNext} →</span>
                <span className="font-bold">{tx(routeNext.title)}</span>
              </Link>
            ) : (
              <Link to="/quiz" className={`${navLink} sm:text-right`}>
                <span className={caption}>{t.pattern.routeDone}</span>
                <span className="font-bold">{t.pattern.routeQuiz} →</span>
              </Link>
            )}
          </div>
        </nav>
      ) : (
        <nav className="mt-12 flex justify-between gap-3 text-sm" aria-label="Pattern">
          {prev ? (
            <Link to={`/pattern/${prev.id}`} className={navLink}>
              <span className={caption}>← {t.pattern.prevPattern}</span>
              <span className="font-bold">{tx(prev.title)}</span>
            </Link>
          ) : (
            <span />
          )}
          {next && (
            <Link to={`/pattern/${next.id}`} className={`${navLink} text-right`}>
              <span className={caption}>{t.pattern.nextPattern} →</span>
              <span className="font-bold">{tx(next.title)}</span>
            </Link>
          )}
        </nav>
      )}
    </article>
  );
}
