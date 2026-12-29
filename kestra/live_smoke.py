"""Exercise a disposable personal Kestra instance on loopback only."""
import base64
import json
import os
from pathlib import Path
import time
import urllib.request
import urllib.error
import uuid

BASE = "http://127.0.0.1:8080/api/v1/main"
AUTH = "Basic " + base64.b64encode(("lab@example.com:" + os.environ.get("KESTRA_LAB_PASSWORD", "")).encode()).decode()
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))

def request(path, data=None, content_type=None, timeout=20):
    headers = {"Authorization": AUTH, "Accept": "application/json"}
    if content_type:
        headers["Content-Type"] = content_type
    req = urllib.request.Request(BASE + path, data=data, headers=headers)
    try:
        with OPENER.open(req, timeout=timeout) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        detail = exc.read(4096).decode(errors='replace')
        raise RuntimeError(f'Kestra {exc.code} for {path}: {detail}') from exc

def execute(values):
    boundary = uuid.uuid4().hex
    body = "".join(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{str(value).lower()}\r\n' for key,value in values.items())
    body += f"--{boundary}--\r\n"
    return request("/executions/personal.lab/fictional_migration_review?wait=true", body.encode(), "multipart/form-data; boundary="+boundary, 90)

def main():
    if not os.environ.get("KESTRA_LAB_PASSWORD"):
        raise RuntimeError("Set the disposable lab password")
    for _ in range(60):
        try:
            request("/flows/search?size=1")
            break
        except (OSError, ValueError):
            time.sleep(3)
    else:
        raise RuntimeError("Kestra API did not become ready")
    flow = Path(__file__).with_name("migration_review.yml").read_bytes()
    request("/flows", flow, "application/x-yaml")
    for blocked in (None,"inventory_valid","network_ready","approval_recorded"):
        result = execute({key:key != blocked for key in ("inventory_valid","network_ready","approval_recorded")})
        expected = "FAILED" if blocked else "SUCCESS"
        state = result["state"]["current"]
        tasks = {task["taskId"]:task["state"]["current"] for task in result.get("taskRunList", [])}
        assert state == expected, (blocked,state,tasks)
        if blocked:
            expected_task = {"inventory_valid":"inventory_gate","network_ready":"network_gate","approval_recorded":"approval_gate"}[blocked]
            assert tasks.get(expected_task) == "FAILED", tasks
            assert "final_review" not in tasks, tasks
        else:
            assert tasks.get("final_review") == "SUCCESS", tasks
        print(f"{blocked or 'all gates approved'}: {state}, execution={result['id']}")
    print("LIVE KESTRA WORKFLOW: PASSED (4 cases)")
if __name__ == "__main__":
    main()
