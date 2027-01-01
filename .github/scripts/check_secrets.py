
import os
import requests

webhook = os.environ["DISCORD_WEBHOOK"]

secrets = [
    "NETLIFY_SITE_ID",
    "NETLIFY_TOKEN",
    "PAF_NPM_URL",
    "PAF_CSS_URL_TEMPLATE",
    "PAF_TOKEN",
    "CSS_FILE_PATH",
    "FONT_DIR",
    "CSS_NAME",
]

fields = []

for name in secrets:
    configured = bool(os.getenv(name))

    fields.append({
        "name": name,
        "value": "Configured" if configured else "Missing",
        "inline": True
    })

response = requests.post(
    webhook,
    json={
        "embeds": [{
            "title": "GitHub Secrets Inventory",
            "color": 5763719,
            "fields": fields,
            "footer": {
                "text": "GitHub Actions"
            }
        }]
    },
    timeout=15
)

response.raise_for_status()

print("Discord notification sent successfully.")
