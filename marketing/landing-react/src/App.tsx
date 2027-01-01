import { useEffect, useState } from "react";
import { CONTENT, type Lang } from "./content";
import { Header } from "./components/Header";
import { Hero } from "./components/Hero";
import { Strata } from "./components/Strata";
import { Ledger } from "./components/Ledger";
import { Gallery } from "./components/Gallery";
import { Footer } from "./components/Footer";
import { EraSequence } from "./components/EraSequence";
import { ERA_FRAMES } from "./media";

export type Era = 0 | 1 | 2 | 3;

export default function App() {
  const [lang, setLang] = useState<Lang>(() => new URLSearchParams(location.search).get("lang") === "en" ? "en" : "fr");
  const [era, setEra] = useState<Era>(0);
  const t = CONTENT[lang];

  // L'époque pilote les variables CSS de toute la page (styles.css : html[data-era]).
  useEffect(() => { document.documentElement.dataset.era = String(era); }, [era]);
  useEffect(() => {
    document.documentElement.lang = lang;
    const en = lang === "en";
    const title = en ? "Afterloom — a co-op game across centuries" : "Afterloom — jeu coopératif à travers les siècles";
    const description = en
      ? "Explore Afterloom, a co-op game in development for 1–4 players. Plant a seed and see what your friends inherit 300 years later."
      : "Découvrez Afterloom, jeu coopératif en développement pour 1 à 4 joueurs. Plantez une graine et découvrez ce que vos amis en héritent 300 ans plus tard.";
    const url = new URL(location.href);
    if (en) url.searchParams.set("lang", "en");
    else url.searchParams.delete("lang");
    if (url.protocol.startsWith("http") && url.href !== location.href) history.replaceState(history.state, "", url);
    const canonical = document.querySelector('link[rel="alternate"][hreflang="' + lang + '"]')?.getAttribute("href");
    if (canonical) document.querySelector('link[rel="canonical"]')?.setAttribute("href", canonical);
    document.title = title;
    document.querySelector('meta[name="description"]')?.setAttribute("content", description);
    const tags = { title, description, url: canonical, locale: en ? "en_GB" : "fr_FR", "locale:alternate": en ? "fr_FR" : "en_GB" };
    for (const [key, value] of Object.entries(tags)) {
      if (value) document.querySelector('meta[property="og:' + key + '"]')?.setAttribute("content", value);
    }
  }, [lang]);

  return (
    <>
      <a className="skip" href="#contenu">{t.skip}</a>
      <Header lang={lang} setLang={setLang} t={t} />
      <main id="contenu">
        <Hero lang={lang} t={t} era={era} setEra={setEra} />
        {ERA_FRAMES && <EraSequence frames={ERA_FRAMES} lang={lang} t={t} setEra={setEra} />}
        <Strata t={t} setEra={setEra} />
        <section className="coop" aria-labelledby="coop-title">
          <h2 id="coop-title">{t.coopTitle}</h2>
          <div className="coop-text">{t.coop.map((p) => <p key={p}>{p}</p>)}</div>
        </section>
        <Ledger t={t} />
        <section className="museum" aria-label={t.museumBy}>
          <blockquote>
            <p>{t.museumQuote}</p>
            <footer>{t.museumBy}</footer>
          </blockquote>
          <p className="museum-text">{t.museumText}</p>
        </section>
        <Gallery lang={lang} t={t} />
        <section className="modes" aria-labelledby="modes-title">
          <h2 id="modes-title">{t.modesTitle}</h2>
          <dl>{t.modes.map(([dt, dd]) => <div key={dt}><dt>{dt}</dt><dd>{dd}</dd></div>)}</dl>
        </section>
        <section className="faq" aria-labelledby="faq-title">
          <h2 id="faq-title">{t.faqTitle}</h2>
          {t.faq.map(([q, a]) => <details key={q}><summary>{q}</summary><p>{a}</p></details>)}
        </section>
        <Footer.Final t={t} />
      </main>
      <Footer.Bottom t={t} />
    </>
  );
}
