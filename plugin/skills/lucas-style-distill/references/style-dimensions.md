# Six-Dimension Style Detection Signals — lucas-style-distill

<!-- Read this while extracting the profile: for each dimension, "detection signals (what counts as a hit)" + "source-evidence requirements" + "academic/technical variant emphasis" + "common misjudgments". -->
<!-- Core red line: every judgment carries source-text evidence; nothing invented. The "evidence requirements" per dimension below are hard constraints, not suggestions. -->
<!-- No hard line breaks inside paragraphs (follow CLAUDE.md). -->

## Contents

- [A. Voice & Persona](#a-voice--persona)
- [B. Syntax](#b-syntax)
- [C. Diction](#c-diction)
- [D. Rhetoric & Imagery](#d-rhetoric--imagery)
- [E. Rhythm & Structure](#e-rhythm--structure)
- [F. Stance & Argumentation](#f-stance--argumentation)
- [Overall emphasis: general vs academic/technical](#overall-emphasis-general-vs-academictechnical)

---

## A. Voice & Persona

What the author's "presence on the page" feels like — who seems to be talking when you read.

**Detection signals** (log a hit whenever you see one):
- **Person**: first person singular ("I think") / first person plural ("we" — inclusive of the reader vs only the author's team) / second person ("you") / fully depersonalized objective register
- **Relation to the reader**: peer-to-peer conversation / lecture from a teacher / debate with an opponent / friendly chat / detached report
- **Attitude**: earnest / playful / austere / eager / detached / condescending / self-deprecating
- **Source of authority**: experience ("I have done X") / data / logical derivation / credentials / citations of big names
- **Humor density**: none / occasional / dense; humor type (deadpan, self-deprecating, irony, banter)
- **Emotional exposure**: restrained to zero emotion / moderate / intense (exclamation marks, strong adjectives)

**Evidence requirements**: person and attitude must quote one sentence with subjective coloring or containing "I/you"; the source of authority must quote the sentence where the load is actually carried.

**Academic/technical variant**: traditional academic prose deliberately **suppresses** persona — depersonalized, passive voice, zero humor, zero emotion; but technical blogs, review-style academic columns, and position papers **amplify** first person and attitude. When deciding, distinguish "traditional journal register" from "academic column register" — their voices differ sharply; do not conflate them.

**Common misjudgment**: reading "restraint" as "no persona". Restraint in academic prose is itself a voice choice (the objective register) — record it as a feature, not as "no feature".

---

## B. Syntax

How sentences are built — habits in length, structure, and punctuation.

**Detection signals**:
- **Sentence-length distribution**: take a run of 5–8 consecutive sentences and count words. All short (most under ~15 words) = clipped-sentence type; alternating long and short = rhythmic type; all long (most over ~30 words) = flowing type; fragment sentences (a word or phrase standing as a sentence) = fractured type
- **Structural preferences**: parallelism (3+ sentences with the same structure) / inversion / active vs passive / ellipsis / balanced antithesis
- **Questions**: rhetorical self-answered ("Is X true? Yes —") / rhetorical challenge / genuine question; how often
- **Ending habits**: stress at the end of the sentence (periodic — key information withheld until last) / stress at the front (loose — point first, elaboration after)
- **Punctuation tics**: em dash (supplement / turn) / semicolon (coordinated long clauses) / ellipsis (deliberate blank) / colon (introducing) / quotation marks (special uses) / parentheses (asides) / all caps / italics / bold — each with its frequency

**Evidence requirements**: sentence-length judgments must quote several consecutive source sentences; punctuation tics must quote sentences containing the punctuation (if multiple exist, quote 2–3 to prove stability).

**Academic/technical variant**:
- **Tense discipline** (core of academic prose): present tense for stating facts, past tense for reporting experiments, present or past for citing others' work — capture the author's tense allocation habits; whether consistent or chaotic is itself a feature
- **Active/passive choice**: traditional disciplines prefer passive ("was measured"), CS / modern journals lean active + "we"; a single author mixing across sections is also a feature
- **Nominalization stacking**: academic prose tends to stack nominalized phrases like "the analysis and optimization of ..." — density is an identifying mark

**Common misjudgment**: judging from a single sentence. Syntactic features need **several consecutive sentences** to be stable — one short sentence does not make a clipped type; you need to see the rhythm.

---

## C. Diction

Preferences and signatures at the vocabulary level.

**Detection signals**:
- **Register**: formal / colloquial / mixed formal and colloquial / mixed Chinese and English; for academic prose, whether it is overly chatty or overly stiff
- **Abstract vs concrete**: preference for big abstract words ("essence", "paradigm", "tension") or for small concrete ones ("cup", "threshold", "wrench")
- **Terminology density**: share of terms; whether a term is explained at first occurrence
- **Signature words and pet phrases**: recurring marker words or phrases ("in other words", "to put it bluntly", "it is worth noting")
- **Hedge vs booster ratio**: hedges ("possibly", "perhaps", "to some extent") against boosters ("obviously", "necessarily", "undoubtedly") — reflects the author's certainty posture
- **Archaic / foreign / jargon**: fondness for classical idiom, untranslated foreign words, in-group slang of a specific community

**Evidence requirements**: signature words and pet phrases must quote ≥2 source occurrences to prove "recurrence"; the hedge/booster ratio must quote one representative example of each.

**Academic/technical variant**:
- **Terminology consistency**: whether the same concept keeps the same term throughout or drifts midway — terminological drift is a hard flaw in academic prose, stability is a feature
- **Abbreviation conventions**: whether "full name (ABBR)" is defined at first occurrence and only the abbreviation is used afterwards; whether or not this is done is an identifying mark
- **Claim-calibration words** (core of academic prose): whether word strength matches evidence — the allocation habit across `show/demonstrate` (strong) vs `suggest/indicate` (medium) vs `may/appear to` (weak). You may borrow the phrasing ladder from `lucas-paper-polish`, but here you only **observe and describe** the author's usage — never rewrite it

**Common misjudgment**: treating "used one rare word" as a signature word. Signature words must **recur** to count as signatures; one-off words do not.

---

## D. Rhetoric & Imagery

How metaphor, analogy, and repetition are deployed for effect.

**Detection signals**:
- **Metaphor / analogy frequency**: almost none / occasional, when explaining a concept / dense and pervasive
- **Source domain** (key): where metaphors draw from — sports / cooking / warfare / biology / machinery / daily life / card and board games / the body / business ... An author who repeatedly draws from the same domain has a signature
- **Devices**: parallelism / rule of three / irony / hyperbole / understatement / repetition / antithesis
- **Motifs and archetype imagery**: the same family of image recurring (e.g. repeated "light/dark", "road/door", "tide")

**Evidence requirements**: every rhetorical judgment quotes one source instance; a source domain must quote ≥2 same-domain metaphors to prove "repeatedly drawing from this domain".

**Academic/technical variant**: academic prose **deliberately suppresses** rhetoric — metaphor appears only when explaining an abstract concept (analogy as scaffolding, not decoration), and motifs and imagery are essentially absent. Technical blogs are looser. When profiling academic prose, "rhetoric is sparse, analogy serves explanation only" is itself a feature to record — not "no rhetoric to write about".

**Common misjudgment**: taking one elegant metaphor as "fond of metaphors". Look at **frequency and stability of the source domain** — a single metaphor is not enough.

---

## E. Rhythm & Structure

How the text advances — openings, transitions, endings, paragraphing.

**Detection signals**:
- **Opening formula**: anecdote / bold assertion / question / scene-setting / striking data / definition-first / quoting others
- **Paragraph length and switching**: uniform short paragraphs / long flowing paragraphs / alternating; hard cuts or soft joints between paragraphs
- **Transition habits**: which words or structures carry the handoff ("but", "in other words", "zooming out", "here is the problem")
- **Ending habits**: callback to the opening / reversal / call to action / deliberate blank / aphorism / open question
- **Lists vs prose**: preference for continuous prose, or fondness for lists and subheads to chunk the text
- **Digressions and asides**: does the author often go off-topic, break in with parentheses or dashes, then pull back to the main line
- **Information-density rhythm**: dense—dense—dense, or loose—dense—loose; is information delivered at an even pace or suddenly dumped

**Evidence requirements**: the opening judgment quotes the first paragraph, the ending judgment quotes the last; transition habits quote 2–3 sentences containing transition words to prove the habit.

**Academic/technical variant**:
- **Topic-sentence habits**: does each paragraph open with one topic sentence followed by support — paragraph discipline is stricter in academic prose than in general writing
- **Section-structure awareness**: does the text follow IMRaD or a similar skeleton; are there bridge paragraphs between sections
- **Figure/table pointing habits**: how the reader is directed to figures and tables ("as shown in Fig. X", "see Table 1"); does the prose duplicate what the figure already shows

**Common misjudgment**: looking only at opening and ending. Rhythm lives in **how the middle advances** — openings and endings are easy to catch, but middle-section habits are the real signature.

---

## F. Stance & Argumentation

How the author makes claims, treats dissenters, and uses evidence.

**Detection signals**:
- **Certainty**: categorical / leaves room / heavily hedged
- **Handling dissent**: direct rebuttal / graceful concession then turn / pretends it does not exist / strawman
- **How concessions are made**: frequency and sincerity of "granted ... however ..." structures
- **How evidence carries the load**: data / appeals to authority / cases / logical derivation / personal experience — which dominates
- **Appeal type**: ratio of logos / pathos / ethos
- **Assumed reader**: presumes the reader already agrees / needs persuading / is an opponent / is a novice
- **Anticipating objections**: does the author proactively raise "someone will say ..." and then respond

**Evidence requirements**: certainty and concession each quote one source sentence; the evidence-carrying style quotes one representative passage of argumentation.

**Academic/technical variant**:
- **Claim-calibration posture** (core of academic prose): do claims always track the strength of the evidence, or run ahead of the data ("prove" on thin evidence = overclaiming). This is a key identifying mark of academic style, and the exact counterpart of what `lucas-paper-polish` calibrates — this skill only observes and describes, never corrects
- **Fairness**: when paraphrasing others' work, does the author state the difference precisely, or flatten it into a strawman for contrast (compare polish's "treat prior work fairly")
- **Qualifier discipline**: whether conclusions are systematically bounded with qualifiers like "on this dataset only", "under condition X"

**Common misjudgment**: equating "confident tone" with "high certainty of claims". Distinguish **confidence of tone** from **whether the claim is actually backed by evidence** — the two can be misaligned.

---

## Overall emphasis: general vs academic/technical

The same article does not need all 6 dimensions weighted equally — adjust weights by genre:

| Dimension | General-article emphasis | Academic/technical emphasis |
|------|------|------|
| A Voice & persona | **heavy** (persona is the soul of general writing) | light (traditional academic suppresses persona; column register is the exception) |
| B Syntax | medium (rhythm, punctuation tics) | **heavy** (tense, active/passive, nominalization) |
| C Diction | medium (register, signature words, hedge/booster ratio) | **heavy** (terminology consistency, abbreviation conventions, claim-calibration words) |
| D Rhetoric & imagery | **heavy** (source domain, motifs) | light (suppressed; analogy only when explaining a concept) |
| E Rhythm & structure | **heavy** (opening/ending, transitions, paragraph rhythm) | medium (topic sentences, section skeleton, figure pointing) |
| F Stance & argumentation | medium (certainty, appeal type) | **heavy** (claim calibration, fairness, qualifier discipline) |

When the genre decision is academic/technical, B/C/F must be developed in depth; when general, A/D/E must be developed in depth. This does not license laxity on the other three — every dimension needs a judgment + evidence; only **depth and length** tilt toward the emphasized ones.
