import requests
import customtkinter as ctk

class BotCripto():
    def __init__(self):
        self.url_base = "https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids="
        self.alias = {"btc": "bitcoin", "eth": "ethereum", "sol": "solana", "doge": "dogecoin", "ada": "cardano"}

    def consultar_precio(self, entrada_usuario):
        entrada_limpia = entrada_usuario.lower().strip()
        if not entrada_limpia:
            return "Escribe algo primero."

        moneda_id = self.alias.get(entrada_limpia, entrada_limpia)
        url_completa = self.url_base + moneda_id
        headers = { "User-Agent": "Mozilla/5.0" }

        try:
            respuesta = requests.get(url_completa, headers=headers)
            if respuesta.status_code == 200:
                datos = respuesta.json()
                if not datos:
                    return f"No encontré '{entrada_usuario}'."
                precio = datos[moneda_id]["usd"]
                return f"{moneda_id.capitalize()}: ${precio:,.2f}"
            else:
                return f"Error del servidor: {respuesta.status_code}"
        except requests.exceptions.ConnectionError:
            return "Error de conexión. Revisa tu red."

mi_bot = BotCripto()

# Configuración visual (El estilo de la app)
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Creamos la Ventana Principal
ventana = ctk.CTk()
ventana.title("Rastreador Cripto Pro 🚀")
ventana.geometry("400x300")

# Función puente
def accion_buscar(event=None):
    moneda_escrita = caja_texto.get()
    resultado = mi_bot.consultar_precio(moneda_escrita)
    etiqueta_resultado.configure(text=resultado)

etiqueta_titulo = ctk.CTkLabel(ventana, text="¿Qué cripto buscas hoy?", font=("Roboto", 20, "bold"))
etiqueta_titulo.pack(pady=20)

caja_texto = ctk.CTkEntry(ventana, placeholder_text="Ej: BTC, Ethereum...", width=200, height=35, font=("Roboto", 14), justify="center")
caja_texto.pack(pady=10)

boton_buscar = ctk.CTkButton(ventana, text="Buscar Precio", font=("Roboto", 14, "bold"), command=accion_buscar)
boton_buscar.pack(pady=15)

etiqueta_resultado = ctk.CTkLabel(ventana, text="Esperando consulta...", font=("Roboto", 16), text_color="#1DB954")
etiqueta_resultado.pack(pady=20)

ventana.bind("<Return>", accion_buscar)

ventana.mainloop()
