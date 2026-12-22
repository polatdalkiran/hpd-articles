# Methods review

I read the stored outputs and `social.py` and hand-checked the model arithmetic. I did not rerun the scripts.

## Claims the social corpus supports (grade D)

**May claim:** complaint themes exist in public posts in eight languages. Per-language counts are descriptive.

**May not claim:**
- Prevalence among teachers, parents or students, or in any country. Language is not country: `zh` is queried mostly in Traditional script, and `en` is not US or GB.
- That T1 is the "most important" teacher problem. T1 is 7.2% of coded complaints (CI 5.5–9.3), T2 7.7%, T3 7.2%. Only English queries named marking.
- Coupling (X1). Within-post body co-occurrence is 0–13 pairs, in posts cut to 600 characters.
- That 60.5% of relevant posts are complaints measures dissatisfaction. It measures what people post.

## Denominators

- Stance C is 903 of 1,493 relevant posts. "Complaints" in the code means C **and** at least one code (723). The 180 uncoded complaints vanish. State this.
- Pooled shares are unweighted over a sample stratified by language, platform and query. They estimate no population.
- Wilson CIs assume independent random draws. They ignore strata, account clustering (up to 5 posts) and coder error. Call them nominal.
- 618 of 723 complaints are Bluesky. All 105 others are English (HN 34, StackExchange 71), so 66% of English complaints are forum posts. English differences are platform effects (parent 29.4% from the StackExchange parenting site; S4 17.5% from the "cheating" query).
- Language cells hold 32–160 complaints (`no` 32). There are 176 code-by-language cells with no multiplicity control. Do not report cells with k<10.

## Reliability

n=194 double-coded posts, only those both coders called relevant. Relevance disagreement is therefore excluded (relevance κ=0.68, 84% agreement; 36% of the sample was irrelevant). Code agreement includes many non-complaints, which inflates observed agreement and AC1 (≥0.93 nearly everywhere). Use κ, and store positive counts per coder. No κ has a CI. The coders' identity is not recorded, and disagreements were not adjudicated. All results use coder A. If both were model passes, do not call it human inter-rater reliability.

**Too unreliable to report individually:**

| code | κ |
|---|--:|
| T5 | -0.01 |
| P4 | 0.00 |
| P5 | 0.00 |
| M1 | 0.26 |
| P3 | 0.49 |
| M2 | 0.53 |
| M3 | 0.53 |
| S1 | 0.59 |
| P1 | undefined (k=4) |

K1 has k=9, with κ=1.00 on few positives. T2, T4 and P2 (κ 0.64–0.66) are indicative only. Reportable: T1 (0.82), T3 (0.92), S2, S3, P6 (≥0.80), S5, S4, K2 (≥0.69). Body-level shares (κ 0.65–0.79) are acceptable with caveats; they are multi-label and sum to 104.8%. T6 (poor grading) is unmeasured because T5 failed.

## Biases to disclose

1. Bluesky users are self-selected, with unknown age and role. Speaker is "other" for 49% of complaints.
2. At most 50 posts per query-window against often thousands of matches (English "homework": 4,351 matches, 42 kept). The ordering is the API default, which I could not verify. This is not random within the window.
3. One 14-day window per month; exam seasons fall unevenly.
4. The five-post author cap runs newest month first, favouring recent months.
5. Queries differ by language. The code comment "never a complaint" is false for the StackExchange queries "cheating" and "grading". Norway yielded only 168 posts and many empty windows.
6. Reddit, Eksi Sozluk, mastodon.social, Apple reviews and YouTube were excluded, and so were mainland Chinese platforms.

## Marking-time model

Arithmetic is correct in every case I checked (1,000 items × 10 s = 166.7 min = 52.1% of 320 min). The author's "170 min" is rounded. The assumptions are the problem:

1. **Inconsistent lesson count.** Five classes meeting once is 200 min of lessons. "Eight lessons" implies eight classes or double periods. At five lessons the same load is 83%. Choose one.
2. **Unsourced rates.** Every pupil submits every item daily in all five classes, with no completion rate. The item counts (4 and 10) are arbitrary. No field cites a source (Rule 1).
3. **Wrong yardstick.** Lesson minutes are not working hours.
4. **Budget table** (2–10 h/week) is back-solved from assumed hours and attributes all marking to these 100 pupils.
5. The grid reaches 937% of lessons without saying which cases are plausible. There is no uncertainty, sampling, automated marking or partial submission. It is a scenario (Rule 5).

## Methods paragraph

We queried public endpoints only. Bluesky `searchPosts` was called with eight language filters (en, tr, de, fr, ja, ko, zh, no) and six queries each, over 24 windows of 14 days, one per month from November 2024 to October 2026. The window end fell 3–27 days into the month. Each call used limit 50 and the default ordering; accounts with an unauthenticated-viewing label were skipped. English Hacker News comments (Algolia; three queries; 20 hits per 28-day window) and the latest 100 StackExchange results per query (three sites, three queries each, no date window) were added. Text was scrubbed of links, handles, e-mails and long numbers, cut to 600 characters, and dropped if under 20 characters or duplicated. Each account was capped at five posts. This left 18,695 posts. With seed 20261122 we drew 480 English and up to 280 posts per other language, round-robin across platform-by-query strata (2,328 coded). A random 18% (419) was recoded. Coders labelled relevance, stance, speaker and up to three problem codes. Shares use Wilson 95% intervals; κ and Gwet's AC1 come from the 194 recoded posts both judged relevant. Results are unweighted and illustrative, not prevalence.
