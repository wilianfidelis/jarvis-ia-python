import requests

from WhatsAppConfig import WhatsAppConfig


class WhatsAppMessenger:
    def __init__(self):
        phone_number_id = "353198414546246"
        access_token = "EAAVQAiZCsgZBsBO3MFP5rS1ZCTqqTSrrJWjdhLAXFqgW4RITRL3IkvuKdvFkyWX43unXoZB4TJVK2TOrlKWQUY6p0BRvRCcx4uZCmtM2u6opb4wCCZAQB5br0G8pTeHKyKq3c3YjiK4DpYZCe4EIzTTwrhOb8ztTSfe9jNAfe6b58C3tvo6lGnzwi6lLubga54UlKC0SKuYnBIdkRSFvf3AlRLfS64ZD"
        self.config = WhatsAppConfig(phone_number_id, access_token)

    def send_message(self, to, template_name, language_code, body_text):
        data = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "template",
            "template": {
                "name": template_name,
                "language": {
                    "code": language_code
                },
                "components": [
                    {
                        "type": "body",
                        "parameters": [
                            {
                                "type": "text",
                                "text": body_text
                            }
                        ]
                    }
                ]
            }
        }

        response = requests.post(self.config.base_url, headers=self.config.headers, json=data)

        if response.status_code == 200:
            print("Message sent successfully!")
        else:
            print(f"Failed to send message. Status code: {response.status_code}")
            print(response.json())

        return response

    def enviarMensagem(self):
        to = "5511947468216"
        template_name = "ultron"
        language_code = "pt_BR"
        body_text = (
            "O mundo não é um lugar ruim, as pessoas que estão nele fazem ser. A humanidade não merece a beleza "
            "que o mundo está disposta a proporcionar.")
        return self.send_message(to, template_name, language_code, body_text)
