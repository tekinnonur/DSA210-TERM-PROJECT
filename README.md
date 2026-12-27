# 📈 The Follower Stock Market: #Seçim2023

**What happens to a politician's Twitter follower count when politics happens?**

DSA210 term project. The plan is to treat the follower counts of Turkish political accounts like stock prices and
run a finance-style **event study** on the 2023 Turkish election.

## Data

- [#Seçim2023 dataset](https://doi.org/10.7910/DVN/QJA1ZW) (ViralLab, Sabancı University): daily follower / friend /
  tweet counts of political accounts, July 2022 – June 2023 (`profiles/account_statistics_*.jsons.gz`)
- [`TwitterAccountList.csv`](https://github.com/ViralLab/Secim2023_Dataset/tree/main/dataset): politician → party mapping

`src/fetch_data.py` downloads the monthly files from Harvard Dataverse and builds:

- `data/secim2023_politician_daily_stats.csv.gz`: one row per account per day (424,502 rows, 1,758 accounts, 350 days)
- `data/accounts.csv`: account info plus party labels (1,284 accounts matched to a party)

**Known gaps:** 15 days are missing (28–30 Apr, 26–31 May, 10–15 Jun 2023).

## Plan

1. Build a sourced calendar of key election events: `data/events.csv` lists 9 events from the Feb 2023 earthquake to the 28 May runoff, each with its date, the accounts involved and a news source
2. ✅ Turn follower counts into daily "returns" and estimate each account's normal growth (`notebooks/analysis.ipynb`)
3. Test whether events cause abnormal follower movements
4. Present the results

**Data citation:** Najafi, A., Mugurtay, N., Zouzou, Y., Demirci, E., Demirkiran, S., Karadeniz, H. A., & Varol, O. (2024).
First public dataset to study 2023 Turkish general election. *Scientific Reports*, 14, 8794. https://doi.org/10.1038/s41598-024-58006-w
