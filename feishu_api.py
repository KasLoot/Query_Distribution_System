import os
from collections import defaultdict
from datetime import datetime

import requests


def lark_writing(query: str, query_details: str, est_time: int, priority: str, person: str, source: str):
    sheet_token = os.environ["LARK_SPREADSHEET_TOKEN"]
    res = requests.post(
        "https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal/",
        json={
            "app_id": os.environ["LARK_APP_ID"],
            "app_secret": os.environ["LARK_APP_SECRET"],
        },
    )
    token = res.json()["tenant_access_token"]
    print("Get token successfully !")

    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}


    url_meta = f"https://open.larksuite.com/open-apis/sheets/v2/spreadsheets/{sheet_token}/metainfo"
    res_meta = requests.get(url_meta, headers=headers)
    meta_data = res_meta.json()["data"]["sheets"][0]

    sheet_name = meta_data["title"]
    sheet_id = meta_data["sheetId"]
    print(f"Page name: {sheet_name}")
    print(f"Page ID: {sheet_id}")

    # Write data
    url_append = f"https://open.larksuite.com/open-apis/sheets/v2/spreadsheets/{sheet_token}/values_append"


    payload = {
        "valueRange": {
            "range": f"{sheet_id}!A:G",
            "values": [
                [query, est_time, priority, person, datetime.now().isoformat(), source, query_details]
            ]
        }
    }

    res2 = requests.post(url_append, json=payload, headers=headers)
    print("Result：", res2.status_code, res2.json())

    if res2.status_code == 200 and res2.json().get("code") == 0:
        print("Success! Please check the form")
    else:
        print("error：", res2.json())




def lark_read_and_group():
    sheet_token = os.environ["LARK_SPREADSHEET_TOKEN"]
    # Step 1️⃣ 拿 token
    res = requests.post(
        "https://open.larksuite.com/open-apis/auth/v3/tenant_access_token/internal/",
        json={
            "app_id": os.environ["LARK_APP_ID"],
            "app_secret": os.environ["LARK_APP_SECRET"],
        },
    )
    res.raise_for_status()
    token = res.json()["tenant_access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Step 2️⃣ 拿 sheetId
    meta_url = f"https://open.larksuite.com/open-apis/sheets/v2/spreadsheets/{sheet_token}/metainfo"
    meta_res = requests.get(meta_url, headers=headers)
    meta_res.raise_for_status()
    meta_data = meta_res.json()["data"]["sheets"][0]
    sheet_id = meta_data["sheetId"]
    sheet_name = meta_data["title"]
    print(f"✅ 表格名稱: {sheet_name}, ID: {sheet_id}")

    # Step 3️⃣ 用 sheetId 讀資料
    range_str = f"{sheet_id}!A:D"
    read_url = f"https://open.larksuite.com/open-apis/sheets/v2/spreadsheets/{sheet_token}/values/{range_str}"
    res_data = requests.get(read_url, headers=headers)
    print("🔍 API 狀態:", res_data.status_code)
    print("🧾 回傳:", res_data.text[:200])
    res_data.raise_for_status()

    result_json = res_data.json()
    values = result_json["data"]["valueRange"]["values"]

    headers_row = values[0]
    rows = [dict(zip(headers_row, row)) for row in values[1:]]

    # Step 4️⃣ 分組
    tasks = defaultdict(list)
    for row in rows:
        person = row.get("PERSON", "Unassigned")
        tasks[person].append({
            "query": row.get("Query", ""),
            "estimated_time": row.get("Estimated time", ""),
            "priority": row.get("Priority", "")
        })

    print("📊 分組結果:", dict(tasks))
    return dict(tasks)






