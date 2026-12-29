# tg-bot 🤖

Bot de Telegram con **cerebro local**: corre un LLM en tu propia máquina (llama.cpp), sin depender de la nube. Tus conversaciones, voz e imágenes no salen de tu servidor.

## ¿Qué hace?

- 💬 Chatea con un modelo local vía OpenAI-compatible API (router llama.cpp en `localhost:8080`).
- 🎤 Escucha notas de voz (Whisper) y responde con voz (edge-tts).
- 🖼️ Entiende fotos (modelos con visión) y puede mandarte imágenes del servidor.
- 🧠 Memoria persistente (`/recuerda`), tareas programadas (`/apuntame`) y varias sesiones por chat.
- 🔀 Cambia de modelo al vuelo con botones (`/modelos`): carga bajo demanda, persiste la elección.
- 🔒 Seguridad: comandos shell peligrosos piden confirmación ✅/❌ por Telegram antes de ejecutarse.
- 🐕 Watchdog + supervisor: se reinventa solo si se congela.

## Instalación

```bash
git clone https://github.com/renzir/tg-bot && cd tg-bot
python3 -m venv venv && source venv/bin/activate   # o pip con --break-system-packages
pip install -r requirements.txt   # opcionales: voz e imágenes (necesita ffmpeg)

# Credenciales (fuera del repo):
echo "TU_TOKEN" > ~/.tg_token
echo "TU_CHATID" > ~/.tg_chatid

./run.sh        # en primer plano; en producción: supervisarlo con supervisar.sh
```

Requiere un router llama.cpp (OpenAI-compatible) escuchando en `localhost:8080` con al menos un modelo cargado.

## Configuración

Todo se ajusta por variables de entorno `TG_*` (modelo, URLs, rutas, voz, visión, seguridad...). La referencia completa está en `config.py`.

## Uso

Escribile al bot por Telegram: mandale texto, voz o fotos, y usá `/comandos` para ver la lista (`/modelo`, `/modelos`, `/estado`, `/memoria`, `/recuerda`...).

## Estructura

| Archivo | Responsabilidad |
|---------|-----------------|
| `main.py` | Punto de entrada: polling + despacho |
| `llm.py` | Cerebro: ask_llm con loop de herramientas + streaming |
| `commands.py` | Comandos `/` del bot |
| `voice.py` | Whisper (transcribir) + edge-tts (responder en voz) |
| `images.py` | Recepción multimodal + envío de imágenes |
| `security.py` | Confirmación de comandos shell peligrosos |
| `models.py` | Sistema de modelos: listar/cambiar/precargar |
| `telegram_api.py` | Cliente Bot API |
| `sessions.py` `memory.py` `tasks.py` | Historial, memoria, tareas |

## Licencia

MIT — ver `LICENSE`.
