import time

import httpx

with httpx.Client(base_url="https://bank.gov.ua", timeout=10.0) as client:
    params = {
        "start": "20261124",
        "end": "20261128",
        "valcode": "EUR",
        "sort": "exchangedate",
        "order": "desc",
        "json": "",
    }
    response = client.get("/NBU_Exchange/exchange_site", params=params)
    print(f"тест всі параментри на місці: {response.status_code}")
    print(f"тест всі параментри на місці: {response.headers.get('content-type')}")
    print(f"тест всі параментри на місці: {response.text[:200]}")

    time.sleep(1)

with httpx.Client(base_url="https://bank.gov.ua", timeout=10.0) as client:
    params = {
        "start": "20261124",
        "end": "20261128",
        "valcode": "EUR",
        "sort": "exchangedate",
        "order": "desc",
    }
    response = client.get("/NBU_Exchange/exchange_site", params=params)
    print(f"тест викинули з параметрів json: {response.status_code}")
    print(f"тест викинули з параметрів json: {response.headers.get('content-type')}")
    print(f"тест викинули з параметрів json: {response.text[:200]}")

    time.sleep(1)

with httpx.Client(base_url="https://bank.gov.ua", timeout=10.0) as client:
    params = {
        "start": "abc",
        "end": "20261128",
        "valcode": "EUR",
        "sort": "exchangedate",
        "order": "desc",
        "json": "",
    }
    response = client.get("/NBU_Exchange/exchange_site", params=params)
    print(f"тест з дата abc: {response.status_code}")
    print(f"тест з дата abc: {response.headers.get('content-type')}")
    print(f"тест з дата abc: {response.text[:200]}")

    time.sleep(1)

with httpx.Client(base_url="https://bank.gov.ua", timeout=10.0) as client:
    params = {
        "start": "20261124",
        "end": "20261128",
        "valcode": "zzz",
        "sort": "exchangedate",
        "order": "desc",
        "json": "",
    }
    response = client.get("/NBU_Exchange/exchange_site", params=params)
    print(f"тест з валютою zzz: {response.status_code}")
    print(f"тест з валютою zzz: {response.headers.get('content-type')}")
    print(f"тест з валютою zzz: {response.text[:200]}")

    time.sleep(1)

with httpx.Client(base_url="https://bank.gov.ua", timeout=10.0) as client:
    params = {
        "start": "20261124",
        "end": "20261128",
        "valcode": "EUR",
        "sort": "exchangedate",
        "order": "desc",
        "json": "",
    }
    response = client.get("/nope", params=params)
    print(f"тест з неправильним шляхом: {response.status_code}")
    print(f"тест з неправильним шляхом: {response.headers.get('content-type')}")
    print(f"тест з неправильним шляхом: {response.text[:200]}")

    time.sleep(1)
