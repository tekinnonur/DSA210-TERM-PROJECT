"""Rebuild data/secim2023_politician_daily_stats.csv.gz and data/accounts.csv from the #Seçim2023 Dataverse release.

Usage:  python src/fetch_data.py
Needs:  pandas, requests  (and TwitterAccountList.csv from https://github.com/ViralLab/Secim2023_Dataset/tree/main/dataset)
"""
import gzip, json, io, requests, pandas as pd

DOI = "doi:10.7910/DVN/QJA1ZW"
API = "https://dataverse.harvard.edu/api"
ACCOUNT_LIST = "https://raw.githubusercontent.com/ViralLab/Secim2023_Dataset/main/dataset/TwitterAccountList.csv"

files = requests.get(f"{API}/datasets/:persistentId/", params={"persistentId": DOI}).json()["data"]["latestVersion"]["files"]
profiles = [f["dataFile"] for f in files if f.get("directoryLabel") == "profiles"]

rows, meta = [], {}
for f in sorted(profiles, key=lambda x: x["filename"]):
    print("downloading", f["filename"])
    raw = gzip.decompress(requests.get(f"{API}/access/datafile/{f['id']}").content).decode()
    for line in raw.strip().split("\n"):
        o = json.loads(line)
        meta[o["id"]] = (o["screen_name"], o["name"], o["created_at"])
        for day, v in (o.get("stats") or {}).items():
            rows.append((day, o["id"], o["screen_name"], v["followers"], v["friends"], v["tweets"]))

df = pd.DataFrame(rows, columns=["date", "account_id", "screen_name", "followers", "friends", "tweets"])
df = df.drop_duplicates(["account_id", "date"], keep="last")
df["screen_name"] = df.account_id.map(lambda i: meta[i][0])          # latest handle

acc = pd.DataFrame([(i, *m) for i, m in meta.items()], columns=["account_id", "screen_name", "name", "created_at"])
lst = pd.read_csv(io.StringIO(requests.get(ACCOUNT_LIST).text))
lst["sn"] = lst["Twitter"].str.rstrip("/").str.split("/").str[-1].str.lower()
lst = lst.drop_duplicates("sn")[["sn", "Full Name", "Political Party", "Party Short", "Notes"]]
acc = acc.assign(sn=acc.screen_name.str.lower()).merge(lst, on="sn", how="left").drop(columns="sn")
acc.columns = ["account_id", "screen_name", "name", "created_at", "full_name", "party", "party_short", "role"]

df = df.merge(acc[["account_id", "full_name", "party_short"]], on="account_id", how="left")
df = df.sort_values(["account_id", "date"])[["date", "account_id", "screen_name", "full_name", "party_short", "followers", "friends", "tweets"]]
df.to_csv("data/secim2023_politician_daily_stats.csv.gz", index=False)
acc.to_csv("data/accounts.csv", index=False)
print(len(df), "rows,", df.account_id.nunique(), "accounts")
