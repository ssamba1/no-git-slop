# A2 report: surface markers of AI-styled writing, what the academic literature supports

Scope: academic papers only (a sibling agent covers GitHub tools and the user's repo). Search date 2026-11-27. Coverage table with counts: `ai-writing-papers-coverage.md` (642 papers screened, 130 full abstracts read, 91 used, 90 of the 91 used papers verified by resolving the arXiv ID or DOI and matching title and authors).

How to read the evidence labels:
- "verified" = I resolved the arXiv ID through the arXiv API or the DOI through Crossref and the title and authors matched. Every citation below is verified unless marked otherwise.
- Numbers are quoted from the abstract or, where noted, from the full-text passage the index returned. I did not read full PDFs for most papers.
- "I believe" or "my recommendation" marks inference that is mine, not the literature's.

## 1. Bottom line

1. The best-supported AI writing signal in the literature is excess style vocabulary (delve, underscore, showcasing, intricate, meticulous, commendable, notably, crucial, comprehensive and their inflections). It is replicated across biomedical, CS, physics, engineering, peer review, Stack Exchange, press releases and even spoken podcasts. But almost every one of those studies is a corpus-level estimate, and the authors say explicitly that the method cannot classify a single document (Kobak et al., doi:10.1126/sciadv.adt3813; Czuma, arXiv:2606.29540).
2. The second tier is structural: low variability (sentence length, paragraph length, feature variance), an informationally dense noun-heavy register with many present participial clauses, fewer hedges and discourse markers, and formulaic rhetorical moves ("not X but Y", lists of three). These are real but register-dependent and degrade on short text.
3. Every signal that works on generated text also fires on some group of human writers: non-native English writers, writers of formal or legal prose, people whose text was lightly polished, autistic writers, and humans who have simply absorbed the new vocabulary. A deterministic checker for commit messages and READMEs should treat these as style lint ("this phrase is overused"), never as authorship claims.
4. Commit messages and PR descriptions are where the literature on agent attribution finds most of the signal (AgenTag, arXiv:2608.00966; Horikawa et al., arXiv:2610.36229), but even the best detector there reaches precision 0.332 at the real agent share. Code comments have almost no stylistic-marker literature.

## 2. Markers ranked by strength of evidence

Ranking criterion (mine): replication across independent corpora, corpus size, presence of a pre/post or controlled design, and whether the effect holds per document rather than only in aggregate.

### Rank 1. Excess style vocabulary (strong at corpus level, weak per document)

Evidence:
- 15.1M PubMed abstracts, counterfactual extrapolation from 2021-2022: delves frequency ratio r = 28.0, underscores r = 13.8, showcasing r = 10.7; common words potential (gap 0.052), findings (0.041), crucial (0.037). Of 379 excess style words in 2024, 66% were verbs and 14% adjectives. Lower bound 13.5% of 2024 abstracts LLM-processed. A 10-word "common set" alone gave a 13.4-point gap: across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within (Kobak et al., doi:10.1126/sciadv.adt3813, full-text passage; preprint arXiv:2406.07016).
- 21 "focal words" in PubMed with occurrences per million 2020 to 2024: delves 0.21 to 14.38, delved 0.12 to 2.90, showcasing 0.59 to 8.79, delve 0.58 to 8.50, boasts 0.11 to 1.15, underscores 4.50 to 45.19, comprehending, intricacies, surpassing, intricate 6.22 to 44.22, underscoring, garnered, showcases, emphasizing, underscore, realm, surpasses, groundbreaking, advancements, aligns (Juzek and Ward, arXiv:2412.11385, appendix table). Follow-up links overuse to learning from human feedback (arXiv:2508.01930).
- Peer reviews, ICLR 2024: commendable 9.8x, meticulous 34.7x, intricate 11.2x more likely per sentence; the paper's appendix lists the top 100 AI-preferred adjectives and adverbs (Liang et al., arXiv:2403.07183, full-text passage). Same framework applied to consumer complaints, press releases, job postings (arXiv:2502.09747).
- Engineering, 1.84M articles: 31 LLM-associated words at 55.4 vs 27.0 per 10,000 words projected (+82%); four same-register control words fell 16% (Cokyasar, arXiv:2611.11174).
- Stack Exchange, 3.8M answers: a fixed 56-word list rose about 14% over trend, about 29% on the least-edited third of sites and not at all on the most-edited third (Liu, arXiv:2611.15172).
- Replications or extensions: arXiv CS about 35% LLM-styled abstracts (Geng and Trotta, arXiv:2404.08627); Korean abstracts with morphological units (arXiv:2609.07447); PMC full texts, 89% of papers show excess vocabulary by end 2025 (Holzwarth et al., arXiv:2608.10715); 103 of 135 candidate terms rose in 2024 PubMed (Matsui, doi:10.5334/pme.1929); new shifts such as "beyond" and "via" in titles (arXiv:2603.25638); synonym clusters move together (arXiv:2506.21817).

Caveats that matter for a checker:
- Decay: after "delve" was publicised in early 2024 its arXiv frequency dropped while "significant" kept rising (Geng and Trotta, arXiv:2502.09606). Detectors trained on older model versions collapse at model-generation boundaries, and vocabulary differences track where they fail (Nakajima and Mizuno, arXiv:2610.11599). Any fixed list goes stale.
- Pre-trend: these terms began rising in 2020, before ChatGPT (Matsui, doi:10.5334/pme.1929).
- Humans now use the words themselves: delve, showcase, boast, intricacies, meticulous rose in unscripted podcast speech, and a preregistered experiment (N = 496) showed people adopt chatbot words (Yakura et al., arXiv:2409.01754).
- Editing erases it (Stack Exchange result above), so absence proves nothing.
- Who uses them more: the lower bound was about 0.05 for UK and Australia but about 0.20 for China, South Korea and Taiwan (Kobak et al., full-text passage); ophthalmology shows faster adoption among non-native-country authors (Berni et al., doi:10.1016/j.ajo.2026.08.011, title and partial abstract only). A lexical flag will land disproportionately on non-native authors.

### Rank 2. Low variability: sentence length, paragraph length, feature variance (strong, but needs length)

- Scientists vs ChatGPT (2023): the largest separators were sentences per paragraph and words per paragraph (higher in humans); standard deviation of sentence length and consecutive-sentence length difference were higher in humans; humans had more sentences under 11 words and over 34 words. 20 features, 99.5% document-level accuracy in one narrow domain (Desaire et al., arXiv:2303.16352, full-text table).
- News: human text has "more scattered sentence length distributions" and more varied vocabulary (Munoz-Ortiz et al., arXiv:2308.09067).
- 250 features on M4: the main difference is variability, much higher in human text, especially in less constrained genres (Zanotto and Aroyehun, arXiv:2412.03025). Discourse structure is also more variable in human text (Kim et al., arXiv:2402.10586).
- Caveat: formal human writing is also low-burstiness (Morloher et al., arXiv:2611.03280; patent claims, arXiv:2607.13044). Commit subjects and one-paragraph PR bodies are too short to measure variance at all.

### Rank 3. Instruction-tuned register: participial clauses, nominalizations, noun-heavy density (strong, controlled design)

- Parallel corpora, Biber's 66 features: GPT-4o uses present participial clauses at 5.3x the human rate (paired Cohen's d = 1.38), "that" clauses as subject 2.6x (d = 0.77), nominalizations 2.1x (d = 1.23), phrasal coordination 1.9x (d = 0.81); agentless passive about half the human rate. Llama base models match humans; instruction tuning creates the gap. Word-level: tapestry, intricate, camaraderie, amidst, vibrant, solace in non-fiction genres (Reinhart et al., arXiv:2410.16107, full-text passages).
- Student essays: ChatGPT has fewer discourse and epistemic markers, more nominalizations (Herbold et al., arXiv:2304.14276).
- Biber multidimensional analysis replicates in English and Czech, larger for instruction-tuned models (Milicka et al., arXiv:2509.10179); across 11 LLMs and 8 genres the differentiators are robust to prompting and decoding, but genre moves style more than source does (Rallapalli et al., arXiv:2604.14111).
- Survey: the most-reported finding is a formal, impersonal style with more nouns, determiners, adpositions and fewer adjectives and adverbs (Tercon and Dobrovoljc, arXiv:2510.05136).
- Deterministic proxy (my inference): the surface form most reachable by regex is the sentence-final participial tail (", highlighting ...", ", ensuring ...", ", underscoring ..."). The papers measure participial clauses with a tagger, not this regex, so the proxy is unvalidated.

### Rank 4. Fewer hedges and concessive connectives, more boosters (moderate, replicated)

- Scientists use "although", "however", "but", "because", "this" more than ChatGPT (Desaire et al., arXiv:2303.16352).
- Engineering corpus after 2022: hedges such as "may" fell 13%, boosters such as "clearly" rose 20% (Cokyasar, arXiv:2611.11174).
- Fewer epistemic markers in ChatGPT essays (Herbold et al., arXiv:2304.14276).
- Not useful as a positive flag (absence of hedges is normal in commit messages). Listed because it explains why generated prose reads overconfident.

### Rank 5. Formulaic rhetorical constructions: antithesis, epanorthosis, "not only ... but also", lists of three (moderate, recent)

- "rather than" style antithesis in ACL papers: 2026 rate 7x the 2019 rate, higher still in GPT-written papers; preference raters and open reward models favour it (Zamaraeva et al., arXiv:2610.10092).
- Epanorthosis ("This is not a course. It is a journey..."): about 2x the human rate in oratory, below human rate in informal Q&A, equal in journalism and encyclopedic prose (Boggia, arXiv:2607.21498). Register-dependent in both directions.
- Expert human detectors cite sentence structure in 35.9% of explanations, naming "not only ... but also", "it's not just this, it's this" and lists of exactly three (Russell et al., arXiv:2501.15654, full-text table). Qualitative, not a measured rate.
- Professional writers' taxonomy of LLM idiosyncrasies includes cliches and unnecessary exposition (Chakrabarty et al., arXiv:2409.14509). Some n-gram "slop" patterns are over 1,000x more frequent in LLM output than in human text (Paech et al., arXiv:2510.15061), but the specific pattern list is model-specific and I did not read it.

### Rank 6. Positive, promotional, praising tone (moderate)

- AI-preferred adjectives in reviews are overwhelmingly evaluative and positive (commendable, innovative, meticulous, noteworthy, invaluable, pivotal, seamless, holistic) (Liang et al., arXiv:2403.07183).
- LLM news text shows more joy and less fear and disgust (Munoz-Ortiz et al., arXiv:2308.09067); calibrated LLM social-media text stays distinguishable mainly on affective tone (Pagan et al., doi:10.1073/pnas.2531748123).
- Wikipedia articles flagged as AI are often self-promotional (Brooks et al., arXiv:2410.08044).

### Rank 7. Vagueness: generic agents, few numbers and proper nouns (moderate, narrow evidence)

- ChatGPT refers to "others" and "researchers"; humans name people, use more numbers and capitals (Desaire et al., arXiv:2303.16352). Human expert detectors note stock names and uniform titles (Russell et al., arXiv:2501.15654). Gao et al. reviewers found suspected generated abstracts "vaguer and more formulaic" (doi:10.1038/s41746-023-00819-6).
- Contradiction to note: Munoz-Ortiz et al. found LLM news used more numbers than human news (arXiv:2308.09067). Direction depends on genre and era.

### Rank 8. Rewriting signature: fewer contractions, first-person pronouns, function words (moderate, one controlled study plus qualitative)

- LLM rewriting of 300 personal narratives: function words, contractions and first-person pronouns decrease; word length and punctuation elaboration increase; voice-preserving prompts shrink but do not reverse this (van Nuenen, arXiv:2604.22142). Expert detectors: formality cited in 12.3% of explanations (Russell et al.).
- AI editing differs from AI generation: generation has a consistent footprint (entropy and lexical diversity), editing mostly does not, so stylometry barely separates AI-edited from human text (Shan et al., arXiv:2608.27855). This is the main limit on any checker: a human commit message polished by an agent looks human.

### Rank 9. Em dash (population-level rise is real, per-document value is weak and model-specific)

- medRxiv, preregistered, 69,632 Discussion sections: share with at least one em dash rose from 4.23% to 11.58% (odds ratio 2.96, 95% CI 2.77-3.17), 20.3% in 2025; the author states it "is a population-level indicator, not a per-paper detector" (Czuma, arXiv:2606.29540).
- US congressional press releases: unspaced em dash density 0.10-0.12 per 1,000 characters through 2024, 0.217 in 2025; frequency ratio 1.55, just above the preregistered 1.5 threshold, but a registered validation gate was breached so the result is labelled exploratory (Czuma, arXiv:2608.05889).
- Strongly model-specific: 0.0 per 1,000 words for Llama models up to 9.1 for GPT-4.1 under a no-markdown instruction; persists when markdown is suppressed (Freeburg, arXiv:2603.27006).
- Conflicting older evidence: in 2023, human scientists used "-" more than ChatGPT (Desaire et al., arXiv:2303.16352), and expert annotators described AI text as "avoiding dashes and ellipses" (Russell et al., arXiv:2501.15654). Both are likely measuring different model eras and, for Desaire, the hyphen character class, not only U+2014. So: the sources conflict, and I do not treat either as wrong.
- Separate from detection: The maintainer's own rule bans em dashes. That is a house style rule and can be enforced as such without any AI claim.

### Rank 10. Markdown formatting in prose (weak as an AI signal, useful as convention lint)

- Expert detectors cite overly consistent formatting (bolded lists, capitalized headings, uniform paragraphs) in 15.0% of explanations (Russell et al., arXiv:2501.15654). Freeburg argues LLMs default to markdown (arXiv:2603.27006).
- READMEs are legitimately markdown, so this only has value in places where markdown is not the convention (commit message bodies, code comments).

### Not usable deterministically

- Lexical diversity: the one feature found robust across 30 LLMs and 10 domains (El Attar et al., arXiv:2606.04177) and ChatGPT differs from L1 and L2 writers on all six diversity dimensions (Kendro et al., arXiv:2508.00086). But the direction conflicts across papers: higher in ChatGPT essays (Herbold et al.) and in LLM-revised arXiv abstracts (Bao et al., arXiv:2505.12218), lower according to the survey's summary (arXiv:2510.05136). A rule needs a direction, and the literature does not give one that holds across models.
- Model-identity fingerprints (97.1% five-way attribution with embeddings, Sun et al., arXiv:2502.12150; n-gram/POS fingerprints, McGovern et al., arXiv:2405.14057) need trained classifiers.

### Software-engineering artifacts specifically

- Agent commits without signatures: AUC up to 0.859, mostly from message verbosity and change size; precision only 0.332 at the observed agent share; poor transfer to held-out agents (TF-IDF AUC 0.524 on Claude Code) (Horikawa et al., arXiv:2610.36229).
- PR descriptions and commit messages carry nearly all agent-attribution signal; code diffs add little; the signal persists after self-disclosure markers are removed (Ghaleb, arXiv:2608.00966). Agents have distinct PR description styles (Watanabe et al., arXiv:2602.17084).
- Self-admitted GenAI usage appears in commit messages, comments and docs (1,292 mentions in 156 repos) (Xiao et al., arXiv:2507.10422); 63.2% of AI PRs change code without touching docs (De Michele and Tantithamthavorn, arXiv:2610.27381).
- Code comments: LLM-generated Javadoc was judged equivalent (58.8%) or superior (27.7%) to originals by experts (Guelman et al., arXiv:2408.14007), i.e. quality is not the signal. The one repo study of LLM-detected comments reports lower grammatical correctness, but it is a detector-proxy study (Ji et al., arXiv:2607.01867). I found no paper measuring marker-word rates in code comments or commit messages. That is a gap, not a finding.
- Code itself: whitespace and indentation features are the strongest code-detection cues (Nirob et al., arXiv:2601.19264); out of scope for a writing checker.

## 3. False positives: which markers fire on human writing, and who is hurt

Most false-positive studies test model-based detectors (perplexity or fine-tuned classifiers), not word lists. I include them because the mechanism they identify (predictable, formal, low-variance text gets flagged) is exactly what a burstiness or register rule would reward or punish.

| Group hurt | Evidence | Which marker family is implicated |
|---|---|---|
| Non-native English writers | 7 detectors, average FPR 61.22% on 91 TOEFL essays vs near zero on US 8th-grade essays; simplifying native essays raised FPR from 5.19% to 56.65% (Liang et al., arXiv:2304.02819, full text). ELL essays more often flagged, non-White ELL essays disproportionately (Stowe et al., arXiv:2512.09292). CEFR proficiency consistently affects accuracy (Li and Wan, arXiv:2502.12611). | Low lexical variety, low variance, formulaic phrasing. Also lexical markers, because non-native-country authors use the marker words more (Kobak et al.; Berni et al.). |
| Professionally edited human text | 135,389 non-native manuscripts and native-edited versions: 13 detectors' FPRs range 0.0% to 100.0%, and score changes track the amount of editing (Park et al., arXiv:2608.26710). | Polish itself. |
| Lightly AI-polished human text | Detectors flag even minimally polished text (Saha and Feizi, arXiv:2502.15666); all 5 detectors misclassify a non-trivial share of LLM-polished peer reviews (Saha et al., arXiv:2603.20450). | Any marker. Policy question: polishing is often allowed. |
| Formal, legal, encyclopedic writers | Patent claims: zero-shot detector FPR 61.3% to 80.5% (Banerjee, arXiv:2607.13044). Median formal native essay rated 99.5% AI; a deployed RoBERTa flags 56% of formal essays at 1% false-alarm rate (Smirnov, arXiv:2605.21653). 76.3% FPR on formal human writing (Creanga and Dinu, arXiv:2610.03110). Wikipedia-style prose misread as AI from low burstiness (Morloher et al., arXiv:2611.03280). | Low burstiness, formality, noun-heavy register. Technical docs and commit messages are in this group by design. |
| Short texts | Fixed thresholds produce more false positives on shorter human texts (Jung et al., arXiv:2502.04528). | Any rate-based rule. Commit subjects are the extreme case. |
| Students | GPTZero: 52 false positives on 114 pre-ChatGPT CS submissions (Orenstrakh et al., arXiv:2307.07411); 14 tools "neither accurate nor reliable" (Weber-Wulff et al., arXiv:2306.15666). | Model detectors generally. |
| Autistic writers | GPT-2 detector flagged a likely-autistic Reddit subcorpus significantly more often, though under 2% in both (Chambers and Kelley, arXiv:2607.14729). | Not straightforwardly mapped to features, per the authors. |
| Anyone stereotyped by readers | Human readers judged international applicants more likely AI users, especially with AI-sounding features (Chu et al., arXiv:2412.18647). In 25M HN and Reddit comments, the features that statistically distinguish AI text do not predict which human comments get accused (Miklian and Katsos, arXiv:2606.12073). Real-world identifications rest on context mismatch, and context-free AI-likeness tools inherit one context's norms (Morgenstern et al., arXiv:2611.08704). | Social, not textual. A tool that says "AI-like" hands people an accusation. |
| Humans who adopted the vocabulary | Spoken use of delve, showcase, boast rose after ChatGPT; brief chatbot exposure transfers the words (Yakura et al., arXiv:2409.01754). Pre-ChatGPT upward trends exist (Matsui). | Lexical markers. |

Counterevidence, reported so it is not silently dropped:
- Czech: no systematic bias against non-native speakers, and current detectors do not rely on perplexity (Al Ali et al., arXiv:2602.05769).
- A vendor report claims its classifier is not biased against non-native speakers (Emi and Spero, arXiv:2402.14873). Vendor-authored, treat as a claim.

## 4. Recommendations for a deterministic checker (no-git-slop)

These are my recommendations, built on the evidence above. The thresholds are proposals to be calibrated, not numbers from the literature.

### What to flag (as style lint with the offending span and a reason, never as "AI detected")

1. Marker-word density in prose (README, docs, PR bodies, commit bodies). Seed list: the Kobak common set (across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within) is too common to use alone; prefer the high-ratio rare forms from Kobak and Juzek-Ward (delve/delves/delved/delving, underscore/underscores/underscoring, showcase/showcasing/showcases, intricate/intricacies, boasts, garnered, realm, surpassing/surpasses, groundbreaking, meticulous/meticulously, commendable, pivotal, seamless/seamlessly, tapestry). Flag only when at least two distinct list words occur in one artifact, or a density per 100 words above a calibrated cutoff. Match inflections, since the papers count them separately.
2. Promotional or praising adjectives in commit messages and PR titles (commendable, groundbreaking, seamless, robust as praise, comprehensive, meticulous, invaluable, cutting-edge). Commit messages are expected to be neutral; this is defensible even when a human wrote it.
3. Formulaic antithesis and epanorthosis in prose: regexes for "not (just|only|merely) X, (but|it's|it is) Y", "isn't just", "This is not X. It is Y.", "rather than" chains. Flag on density (for example two or more per artifact), since single uses are normal (Zamaraeva et al. found about one in ten 2026 uses annoying to raters, not all).
4. Sentence-final participial tails (", ensuring ...", ", highlighting ...", ", underscoring ...", ", showcasing ..."), on density only. Unvalidated regex proxy for Reinhart et al.'s strongest feature; label it as such in the rule docs.
5. Markdown structure where it is not the convention: headers or bold in commit message bodies, emoji section headers in commit messages. Convention lint, independent of authorship.
6. Em dashes: enforce only as a configurable house-style rule (the maintainer's rule), reported with a count. Do not present it as AI evidence; the per-document evidence does not support that and it is model-specific.

### What never to flag

1. A single marker word. Corpus-level studies justify nothing at the level of one sentence.
2. Sentence-length variance, burstiness, paragraph length, or lexical diversity on commit messages, PR titles, code comments, or any text under a few hundred words. Short and formal text is exactly where false positives concentrate.
3. Formality, absence of contractions, absence of typos, absence of hedges, perfect grammar. These describe good technical writing and non-native careful writing.
4. Markdown headers, bullets and bold in README and docs files.
5. Non-English text with the English word list (the Korean study shows markers are language-specific).
6. Anything phrased as a claim about who wrote the text. Output "overused phrase", "promotional tone", "formulaic construction", never "AI-generated".

### How to keep false positives low

1. Calibrate every rule on pre-November-2022 human text of the same artifact type: commit messages, PR bodies and READMEs from the history of established repos. Measure each rule's firing rate there and publish it in the rule docs. My proposed target: no rule ships that fires on more than about 1% of pre-2022 artifacts at default settings.
2. Per-repo baseline: compare against the repo's own pre-2023 history when available, so a project whose humans always wrote "comprehensive" is not flagged.
3. Require co-occurrence of independent families (for example a marker word plus an antithesis plus a participial tail) before raising severity above "info".
4. Scope by file type (commit vs README vs comment) with different rule sets.
5. Domain allowlists: "robust" in statistics, "comprehensive" in test suite names, "realm" in a game, "delve" in a project called Delve.
6. Version the word list and re-check it on each major model release. Lists decay (Geng and Trotta, arXiv:2502.09606) and detectors break across model generations (Nakajima and Mizuno, arXiv:2610.11599).
7. Make every rule disableable in config and show the matched span, so users can see why and disagree.

## 5. What I did not cover or could not verify

- I read full abstracts for 130 papers and full-text passages for 6 (Kobak et al., Liang et al. 2403.07183, Liang et al. 2304.02819, Juzek and Ward, Reinhart et al., Russell et al., Desaire et al.). I did not read full PDFs of the rest, so per-word tables, exact feature definitions and limitations sections beyond those passages are unread.
- The 384 title-only and 128 excerpt rows in the coverage table were screened, not read. 322 further retrieved papers failed my keyword prefilter and were never shown to me.
- Masukume (medRxiv, doi:10.1101/2024.05.31.24308296) is unverified: Crossref did not return a title for that DOI. It is not relied on for any conclusion.
- Liang et al., Nature Human Behaviour (doi:10.1038/s41562-025-02273-8) resolved, but the index served only a truncated abstract, so I use none of its numbers.
- Berni et al. (doi:10.1016/j.ajo.2026.08.011) resolved; only title and partial abstract read.
- I found no paper measuring marker-word rates specifically in commit messages, PR descriptions or code comments. The sibling agent's GitHub-side data would be the only way to calibrate there.
- Many cited papers are 2026 arXiv preprints without peer review.

## 6. References (all verified unless marked)

Verification method: arXiv IDs resolved through export.arxiv.org API, DOIs through api.crossref.org, on 2026-11-27; title and author list matched the index record in every case listed. Journal volume and pages are given where Crossref returned them.

Journal articles (DOI resolved via Crossref):
- Kobak D, Gonzalez-Marquez R, Horvat E-A, Lause J. Delving into LLM-assisted writing in biomedical publications through excess vocabulary. Science Advances 11 (2025). doi:10.1126/sciadv.adt3813. PMID 40601754 (index-listed).
- Matsui K. Delving Into PubMed Records: How AI-Influenced Vocabulary has Transformed Medical Writing since ChatGPT. Perspectives on Medical Education 14:882-890 (2025). doi:10.5334/pme.1929. PMID 41356414 (index-listed).
- Liang W, Zhang Y, Wu Z, Lepp H, et al. Quantifying large language model usage in scientific papers. Nature Human Behaviour 9:2599-2609 (2025). doi:10.1038/s41562-025-02273-8. PMID 40760036 (index-listed).
- Berni A, Ting DSW, Caputo G, Russo A, et al. AI Writing Vocabulary in Ophthalmology: Faster Non-Native Adoption, Unchanged Outcomes. American Journal of Ophthalmology 292:91-98 (2026). doi:10.1016/j.ajo.2026.08.011. PMID 42586190 (index-listed).
- Pagan N, Tornberg P, Bail CA, Barrie C, et al. AI-generated language remains systematically distinguishable from human communication. PNAS 123 (2026). doi:10.1073/pnas.2531748123.
- Sourati Z, Ziabari AS, Dehghani M. The homogenizing effect of large language models on human expression and thought. Trends in Cognitive Sciences 30:805-816 (2026). doi:10.1016/j.tics.2026.01.003.
- Gao CA, Howard FM, Markov NS, Dyer EC, et al. Comparing scientific abstracts generated by ChatGPT to real abstracts with detectors and blinded human reviewers. npj Digital Medicine 6 (2023). doi:10.1038/s41746-023-00819-6. PMID 37100871 (index-listed).
- Unverified: Masukume G. The Impact of AI on Scientific Literature: A Surge in AI-Associated Words in Academic and Biomedical Writing. medRxiv (2024). doi:10.1101/2024.05.31.24308296 (Crossref returned no title).

arXiv preprints (resolved via arXiv API; first authors shown, full author lists confirmed against the API):
Kobak et al. 2406.07016; Juzek and Ward 2412.11385; Juzek and Ward 2508.01930; Yakura et al. 2409.01754; Geng and Trotta 2502.09606; Geng and Trotta 2404.08627; Geng, Dong, Poibeau 2603.25638; Galpin, Anderson, Juzek 2506.21817; Bao et al. 2505.12218; Holzwarth, Gonzalez-Marquez, Kobak 2608.10715; Xu et al. 2408.17325; Cokyasar 2611.11174; Liang et al. 2403.07183; Liang et al. 2502.09747; Liu 2611.15172; Lee 2609.07447; DeHaan et al. 2505.17327; Czuma 2606.29540; Czuma 2608.05889; Freeburg 2603.27006; Sun et al. 2502.12150; Paech et al. 2510.15061; Wu et al. 2604.19139; Boggia 2607.21498; Zamaraeva et al. 2610.10092; Chakrabarty, Laban, Wu 2409.14509; Desaire et al. 2303.16352; Reinhart et al. 2410.16107; Munoz-Ortiz, Gomez-Rodriguez, Vilares 2308.09067; Zanotto and Aroyehun 2412.03025; McGovern et al. 2405.14057; Milicka, Marklova, Cvrcek 2509.10179; El Attar et al. 2606.04177; Shan, Lee, Hao 2608.27855; Herbold et al. 2304.14276; Guo et al. 2301.07597; Kendro, Maloney, Jarvis 2508.00086; Tercon and Dobrovoljc 2510.05136; Russell, Karpinska, Iyyer 2501.15654; Kim et al. 2402.10586; Rallapalli et al. 2604.14111; Liang et al. 2304.02819; Park, Jeong, Kim 2608.26710; Al Ali, Helcl, Libovicky 2602.05769; Banerjee 2607.13044; Chambers and Kelley 2607.14729; Stowe et al. 2512.09292; Li and Wan 2502.12611; Basu, Zhang, Raheja 2512.11505; Smirnov 2605.21653; Emi and Spero 2402.14873; Weber-Wulff et al. 2306.15666; Saha and Feizi 2502.15666; Saha et al. 2603.20450; Morloher, Reschke, Mady 2611.03280; Creanga and Dinu 2610.03110; Orenstrakh et al. 2307.07411; Jung et al. 2502.04528; Nakajima and Mizuno 2610.11599; Chu et al. 2412.18647; Sourati et al. 2502.11266; Padmakumar and He 2309.05196; Burtch 2607.13077; Filimonovic et al. 2511.11687; van Nuenen 2604.22142; Anderson, Shah, Kreminski 2402.01536; Morgenstern et al. 2611.08704; Miklian and Katsos 2606.12073; Yeung et al. 2606.22689; Brooks, Eggert, Peskoff 2410.08044; La Cava, Aiello, Tagarelli 2510.07226; Watanabe et al. 2602.17084; Xiao et al. 2402.08967; Lopes et al. 2401.17622; Horikawa et al. 2610.36229; Ghaleb 2608.00966; Ji et al. 2607.01867; Guelman et al. 2408.14007; Xiao et al. 2507.10422; Nirob et al. 2601.19264; Al Mujahid and Imran 2601.07786; De Michele and Tantithamthavorn 2610.27381; Xue et al. 2404.14824.
