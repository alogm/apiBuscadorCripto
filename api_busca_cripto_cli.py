import requests

class BotCripto():
    def __init__(self):
        # 1. Cambiamos a la URL de CoinGecko (Plan B)
        self.url_base = "https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids="
        print("🤖 Bot Cripto (Motor CoinGecko) iniciado.")

    def consultar_precio(self, moneda):
        url_completa = self.url_base + moneda.lower()
        headers = { "User-Agent": "Mozilla/5.0" }

        try:
            respuesta = requests.get(url_completa, headers=headers)

            if respuesta.status_code == 200:
                datos = respuesta.json()

                # 2. CoinGecko nos responde con un JSON diferente: {"bitcoin": {"usd": 64500.50}}
                # Así que ajustamos las "llaves" para sacar el precio
                precio = datos[moneda.lower()]["usd"]

                print(f"\n🪙 El precio de {moneda.capitalize()} es: ${precio:,.2f}")

            else:
                print(f"⚠️ Error del servidor: {respuesta.status_code}")

        except requests.exceptions.ConnectionError:
            print(f"❌ Error de conexión al buscar '{moneda}'.")
        except KeyError:
            print(f"❌ Error: No se encontró la moneda '{moneda}'.")

mi_bot = BotCripto()

mi_bot.consultar_precio("bitcoin")
mi_bot.consultar_precio("ethereum")
