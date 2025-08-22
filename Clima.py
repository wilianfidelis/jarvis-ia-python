import requests


class Clima:
    def __init__(self):
        self.token = "1d523a9bc4d25ce86e2c97e35ea627d1"
        self.base_url = "http://api.openweathermap.org/data/2.5/weather?"

    def obter_clima(self, cidade):
        complete_url = f"{self.base_url}appid={self.token}&q={cidade}"
        response = requests.get(complete_url)
        retorno = response.json()

        if retorno["cod"] == 200:
            valor = retorno["main"]
            current_temperature = valor["temp"]
            current_humidity = valor["humidity"]
            tempo = retorno["weather"]
            weather_description = tempo[0]["description"]

            clima = (f"Em {cidade} a temperatura é de {int(current_temperature - 273.15)} graus Celsius e "
                     f"umidade de {current_humidity}% com condição de {weather_description}.")
        else:
            clima = f"Não foi possível obter o clima para {cidade}. Verifique o nome da cidade e tente novamente."

        return clima
