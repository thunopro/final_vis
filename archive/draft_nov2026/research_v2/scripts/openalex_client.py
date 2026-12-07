"""Minimal cached OpenAlex client (no personal contact info is sent).

Every response is cached on disk (data/cache/<sha1>.json) so that re-running the
pipeline never re-spends API budget and so the exact raw responses are archived.
An optional API key can be supplied via the OPENALEX_API_KEY environment variable.
"""
import hashlib, json, os, time, urllib.error, urllib.parse, urllib.request

BASE = "https://api.openalex.org/works"
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "cache")
os.makedirs(CACHE, exist_ok=True)


def get(params: dict, retries: int = 6) -> dict:
    key = json.dumps(params, sort_keys=True)
    path = os.path.join(CACHE, hashlib.sha1(key.encode()).hexdigest() + ".json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)["response"]
    q = dict(params)
    if os.environ.get("OPENALEX_API_KEY"):
        q["api_key"] = os.environ["OPENALEX_API_KEY"]
    url = BASE + "?" + urllib.parse.urlencode(q)
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "academic-research-script/1.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code in (401, 429, 500, 502, 503) and i < retries - 1:
                time.sleep(3 * (i + 1))
                continue
            raise
        except Exception:  # network hiccup
            if i == retries - 1:
                raise
            time.sleep(3 * (i + 1))
    with open(path, "w") as f:
        json.dump({"params": params, "retrieved": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "response": data}, f)
    time.sleep(1.2)  # boolean searches are limited to 1 request/second
    return data


def group_by(filter_str: str, key: str) -> dict:
    d = get({"filter": filter_str, "group_by": key})
    return {g["key"]: g["count"] for g in d["group_by"]}
