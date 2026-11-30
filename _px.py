
import json,urllib.request,datetime
syms=["AMZN","MSFT","META","GOOG","NVDA","HSBA.L","SHEL.L","REL.L","VWRP.L","SGLN.L","IGLS.L","GBPUSD=X"]
for s in syms:
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/{s}?range=7d&interval=1d"
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=20))
        r=d["chart"]["result"][0];ts=r["timestamp"];c=r["indicators"]["quote"][0]["close"]
        print(s,[(datetime.datetime.utcfromtimestamp(t).strftime("%m-%d"),round(x,4) if x else None) for t,x in zip(ts,c)][-4:], r["meta"].get("regularMarketPrice"), r["meta"].get("regularMarketTime"))
    except Exception as e: print(s,"ERR",e)
