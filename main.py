from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse, JSONResponse

app = FastAPI()

VERIFY_TOKEN = "mi_token_secreto"  # <-- este debe coincidir con el que pongas en Meta

@app.get("/webhook")
async def verify_webhook(request: Request):
    """
    Meta llama este endpoint con un GET para verificar el webhook.
    Debemos devolver el hub.challenge si el token coincide.
    """
    params = request.query_params
    mode = params.get("hub.mode")
    token = params.get("hub.verify_token")
    challenge = params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return PlainTextResponse(challenge, status_code=200)
    else:
        return PlainTextResponse("Error de verificación", status_code=403)


@app.post("/webhook")
async def receive_webhook(request: Request):
    """
    Meta llama este endpoint con un POST cada vez que llega un mensaje/evento.
    """
    data = await request.json()
    print("📩 Webhook recibido:", data)  # Para debug en logs de Railway

    # Podés procesar el mensaje aquí (ejemplo: responder, guardar en DB, etc.)
    return JSONResponse(content={"status": "ok"}, status_code=200)

