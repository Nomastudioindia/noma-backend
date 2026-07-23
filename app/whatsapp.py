import requests

from app.config import META_ACCESS_TOKEN, PHONE_NUMBER_ID


def send_text_message(to: str, message: str):
    url = f"https://graph.facebook.com/v23.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {META_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {
            "body": message
        }
    }

    print("PHONE_NUMBER_ID:", PHONE_NUMBER_ID)
    print("TO:", to)
    print("TOKEN:", META_ACCESS_TOKEN[:20])

    response = requests.post(url, headers=headers, json=payload)

    print("Status:", response.status_code)
    print(response.text)

    return {
        "status": response.status_code,
        "response": response.json()
    }


def send_template_message(to: str, template_name: str, parameters: list):
    url = f"https://graph.facebook.com/v23.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {META_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "template",
        "template": {
            "name": template_name,
            "language": {
                "code": "en_US"
            },
            "components": [
                {
                    "type": "body",
                    "parameters": parameters
                }
            ]
        }
    }

    response = requests.post(url, headers=headers, json=payload)

    print("Status:", response.status_code)
    print(response.text)

    return {
        "status": response.status_code,
        "response": response.json()
    }

def send_order_confirmation(to: str):
    url = f"https://graph.facebook.com/v23.0/{PHONE_NUMBER_ID}/messages"

    headers = {
        "Authorization": f"Bearer {META_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "template",
        "template": {
            "name": "order_confirmed_v1",
            "language": {
                "code": "en_US"
            },
            "components": [
                {
                    "type": "header",
                    "parameters": [
                        {
                            "type": "image",
                            "image": {
                                "link": "https://YOUR_IMAGE_LINK_HERE"
                            }
                        }
                    ]
                },
                {
                    "type": "body",
                    "parameters": [
                        {
                            "type": "text",
                            "text": "Arnav"
                        },
                        {
                            "type": "text",
                            "text": "NM10458"
                        },
                        {
                            "type": "text",
                            "text": "Isla Linen Shirt — Size M"
                        }
                    ]
                }
            ]
        }
    }

    print("========== TEMPLATE DEBUG ==========")
    print("PHONE_NUMBER_ID:", PHONE_NUMBER_ID)
    print("Template:", payload["template"]["name"])
    print("Language:", payload["template"]["language"]["code"])
    print("Recipient:", to)
    print("====================================")

    response = requests.post(url, headers=headers, json=payload)

    print("Status Code:", response.status_code)
    print("Response:", response.text)

    return response.json()
