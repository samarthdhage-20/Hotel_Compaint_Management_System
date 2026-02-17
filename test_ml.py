import requests

res = requests.post(
    "http://127.0.0.1:8000/analyze-review",
    json={"review": "Bathroom not clean but food was good"}
)

print(res.json())

