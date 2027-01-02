# 📈 The Follower Stock Market: #Seçim2023

**What happens to a politician's Twitter follower count when politics happens?**

I treated the follower counts of ~1,750 Turkish political accounts like stock prices and ran a finance-style
**event study** on the 2023 Turkish election: earthquake, opposition crisis, candidate announcement, election day,
endorsements. The result is a picture of how Turkish political Twitter reacted in real time.

> **TL;DR**
> - Political events move the whole market: on event days **4.9%** of accounts show an abnormal follower spike, against **2.2%** on random days (permutation p = 0.0003).
> - Election night was the biggest political shock in the data. Kılıçdaroğlu gained **+447k followers in one day**, a 46σ move.
> - Sinan Oğan, the 5% "kingmaker", grew **+21.6% in 8 days**: 2nd of 1,003 accounts by absolute gain.
> - The day after he endorsed Erdoğan he **lost 89k followers**, his worst day in the data. On that same day his former ally Ümit Özdağ **gained 77k**. Their daily changes went from moving together (ρ = +0.84) to moving in opposite directions (ρ = −0.43).
> - Followers ≠ votes: İnce held **17.7%** of the candidates' followers and got **0.44%** of the votes.

---

## 1. Data

| Source | What | How it is used |
|---|---|---|
| [#Seçim2023 dataset](https://doi.org/10.7910/DVN/QJA1ZW) (ViralLab, Sabancı University) – `profiles/account_statistics_*.jsons.gz` | Daily follower / friend / tweet counts of political accounts, Jul 2022 – Jun 2023 | Main time series |
| [`TwitterAccountList.csv`](https://github.com/ViralLab/Secim2023_Dataset/tree/main/dataset) | Politician → party mapping | Party labels (1,284 of 1,758 accounts matched) |
| `data/events.csv` (built by me, every row has a news source) | 9 key events of the election | Event windows |
| YSK first-round results | Presidential vote shares | Section 7 |

**Final table:** `data/secim2023_politician_daily_stats.csv.gz`, with **424,502 rows** (account × day), **1,758 accounts** and **350 days**.
It can be rebuilt with `python src/fetch_data.py`.

**Data gaps.** 15 days are missing: 28–30 Apr, **26–31 May** and 10–15 Jun. Because of this the **runoff (28 May) cannot be observed directly**.
The number of tracked accounts also grows over time; for example, Oğan is tracked only from 21 Apr 2023.

![coverage](figures/01_coverage.png)

## 2. Method: follower counts as stock prices

1. **Return**: daily log-growth of followers in %/day. Gaps are spread evenly across the missing days.
2. **Normal return**: median of the account's own previous 30 days.
3. **Abnormal return** = return − normal return. It is turned into a **robust z-score** using the MAD (median absolute deviation), so one huge jump does not hide the next one.
4. **Spike**: z > 5, counted only for accounts with ≥ 1,000 followers.
5. **Timing**: counts are daily snapshots, so an evening event on day *D* shows up on *D+1*. Event windows therefore cover days **0, +1, +2**.

## 3. The big picture

![candidates](figures/02_candidates.png)

The jumps line up with the calendar. Every opposition figure rises after the earthquake. Kılıçdaroğlu steps up after
6 March and again on election night. Oğan's curve shoots up after round 1 and then breaks the day after his endorsement.
Özdağ's curve takes off right when Oğan's breaks.

## 4. H1: Do political events move the whole market?

- **H0:** On event days, the share of accounts with an abnormal spike is the same as on other days.
- **H1:** It is higher on event days.

![spikes](figures/03_market_spikes.png)

| | mean % of accounts spiking |
|---|---|
| event windows (22 days) | **4.91%** |
| all other days (283 days) | 1.91% |
| random 3-day windows (10,000 permutations) | 2.15% |

Mann-Whitney U one-sided p = 2.0·10⁻⁵ and permutation p = 0.0003, so **H0 is rejected.**
The two biggest days in the whole year are 7 Feb (earthquake, 14.7% of accounts) and 15 May (election night, 13.6%).

## 5. H2: Did each event move *its own* actors?

Each actor's 3-day cumulative abnormal return (CAR) is compared with every other 3-day window in that same actor's history.

| Event | Actor | CAR (%) | empirical p |
|---|---|---|---|
| İYİ leaves the Table of Six (3 Mar) | Akşener | +0.55 | 0.031 ✅* |
| Kılıçdaroğlu named candidate (6 Mar) | Kılıçdaroğlu | +0.69 | 0.050 ✅* |
| Election date decree (10 Mar) | Erdoğan | −0.03 | 0.59 |
| İnce withdraws (11 May) | İnce | +0.35 | 0.13 |
| Round 1 (14 May) | Erdoğan | +0.60 | 0.006 ✅ |
| Round 1 (14 May) | Kılıçdaroğlu | +4.87 | <0.001 ✅ |
| Round 1 (14 May) | Oğan | +8.32 | <0.001 ✅ |
| Oğan endorses Erdoğan (22 May) | Oğan | −6.33 | 0.094 |
| Oğan endorses Erdoğan (22 May) | Erdoğan | −0.01 | 0.86 |

Moments of **uncertainty** (the opposition crisis, election night) move followers. Formal or expected steps (the decree)
do not. Erdoğan's account, the largest one with 20M+ followers, barely reacts to anything except election night.
Oğan's endorsement drop is large (−6.3%), but it is not significant at the 5% level, because he has only 32 comparison windows
and all of them are from an already turbulent period.

\* Borderline: these two do not survive the correction for multiple testing (section 9.3), so they are suggestive only.
The election-night effects remain significant after the correction.

## 6. H3: The kingmaker and the unfollow wave

![kingmaker](figures/04_kingmaker.png)

- **H3a:** Between 14 and 22 May, Oğan gained **+384k followers (+21.6%)**. That is the **2nd largest absolute gain of 1,003 accounts** (only Kılıçdaroğlu gained more) and the **3rd largest % growth**.
- **H3b:** On 23 May, the morning after his endorsement of Erdoğan, Oğan **lost 88,775 followers**. Over the same day his ally Özdağ, who would endorse Kılıçdaroğlu, **gained 76,812**.
  The Spearman correlation of their daily changes was **+0.84** before the endorsement (p < 0.001, n = 27) and **−0.43** after it (p = 0.14, n = 13).
  The sign flip is consistent with nationalist followers leaving Oğan and moving to Özdağ. However, the post-endorsement window is short, so this part is suggestive rather than proven.

## 7. Followers ≠ votes

![votes](figures/05_followers_vs_votes.png)

| | share of the 4 candidates' followers (13 May) | 1st-round vote share |
|---|---|---|
| Erdoğan | 51.7% | 49.52% |
| Kılıçdaroğlu | 26.2% | 44.88% |
| Oğan | 4.4% | 5.17% |
| İnce | 17.7% | 0.44% |

Twitter overweights İnce by a factor of 40 and underweights Kılıçdaroğlu by about 40%. A follower count is not a poll.

## 8. Party level

Median daily follower growth of a typical member account (%/day):

| party | pre-campaign (Jul 2022 – 5 Feb 2023) | campaign (10 Mar – 13 May) |
|---|---|---|
| MEMLEKET | 0.019 | **0.195** |
| ZAFER | 0.026 | 0.049 |
| İYİ | 0.032 | 0.035 |
| HDP | 0.009 | 0.022 |
| CHP | 0.013 | 0.021 |
| MHP | 0.008 | 0.013 |
| DEVA | 0.000 | 0.013 |
| AKP | 0.004 | 0.004 |
| GELECEK | 0.000 | 0.000 |

During the campaign, growth differs strongly between parties (Kruskal-Wallis H = 129.1, p = 4·10⁻²⁴). The new and small parties
(Memleket, Zafer) grew fastest. AKP members, the most established group, did not accelerate at all.

## 9. Robustness

### 9.1 Controlling for platform-wide moves (market model)

Finance measures a stock's abnormal return *relative to the market*: if everything falls 2%, a stock that falls 2% did
nothing special. Twitter-wide events (spam purges, outages, access restrictions) move every account at once, so the
daily **market return** is defined as the median growth of all tracked accounts that day, and each account's return is
measured against it before repeating the baseline and z-score steps.

![market](figures/06_market_index.png)

| model | event windows | other days | ratio | permutation p |
|---|---|---|---|---|
| raw (main analysis) | 4.91% | 1.91% | 2.56 | 0.0003 |
| market-adjusted | 4.58% | 1.91% | 2.39 | 0.0001 |

The results barely change, and every actor-level CAR in section 5 keeps its sign and size (for example, Kılıçdaroğlu on
election night goes from +4.87% to +4.90%). The findings are **not** an artefact of Twitter-wide moves.
The market index also tells its own story: the whole political market grows fastest around the earthquake and the
March opposition crisis, and it stalls close to zero growth after the first round.

### 9.2 Do the results depend on my settings?

Two settings in the method are arbitrary: the spike threshold (z > 5) and the baseline window (30 days). H1 was re-run
for all 9 combinations (2,000 permutations each). The table shows the ratio of spiking accounts on event windows vs other days:

| baseline window | z > 3 | z > 5 | z > 7 |
|---|---|---|---|
| 15 days | 2.25 | 2.69 | 2.81 |
| 30 days | 2.17 | **2.56** | 2.63 |
| 60 days | 2.29 | 2.69 | 2.81 |

Every combination gives a ratio between 2.2 and 2.8. In 7 of the 9, not one of the 2,000 random placements beat the real calendar (p < 0.0005), and the other two have p ≤ 0.0015. **H1 does not depend on my choice of settings.**

### 9.3 Many tests at once: false discovery rate

Section 5 runs one test per (event, actor) pair, and with many tests some small p-values appear by chance. After the
Benjamini-Hochberg correction (5% false discovery rate), only the **election-night** effects survive: Erdoğan
(adjusted p = 0.021), Kılıçdaroğlu and Oğan (both < 0.001). The 3 March and 6 March effects (adjusted p = 0.078 and 0.099)
are borderline and should be read as suggestive.

## 10. Limitations

- The runoff falls inside a data gap (26–31 May).
- The counts are *net* numbers: they show gains minus losses, not who followed whom. The Oğan → Özdağ "transfer" is based on timing only. The follower-network files in the dataset could test it at the account level, which is possible future work.
- 8 Feb 2023: access to Twitter was restricted in Türkiye ([NetBlocks](https://netblocks.org/reports/twitter-restricted-in-turkey-in-aftermath-of-earthquake-oy9LJ9B3)), so the earthquake window mixes political, humanitarian and platform effects.
- Some large spikes (10–13 Feb, 10 Apr) are outside the event calendar. Not every big move has a political label.
- The events were chosen by me. Debates, scandals and similar news are not in the calendar, so some of them may sit inside the "normal" days.

## 11. Repository

```
data/                 final CSVs + sourced event calendar
notebooks/analysis.ipynb   the full analysis (all numbers above come from here)
figures/              exported figures
src/fetch_data.py     rebuilds the data from Harvard Dataverse
src/build_notebook.py generates the notebook
```

Reproduce: `pip install -r requirements.txt`, then `python src/fetch_data.py` (optional), then run `notebooks/analysis.ipynb`.

**Data citation:** Najafi, A., Mugurtay, N., Zouzou, Y., Demirci, E., Demirkiran, S., Karadeniz, H. A., & Varol, O. (2024).
First public dataset to study 2023 Turkish general election. *Scientific Reports*, 14, 8794. https://doi.org/10.1038/s41598-024-58006-w
