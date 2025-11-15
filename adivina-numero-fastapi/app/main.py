from fastapi import FastAPI, HTTPException, Query
raise HTTPException(status_code=400, detail="min_value debe ser menor que max_value")


with _lock:
if req.seed is not None:
rnd = random.Random(req.seed)
secret = rnd.randint(req.min_value, req.max_value)
else:
secret = random.randint(req.min_value, req.max_value)


_state.update({
"running": True,
"secret": secret,
"attempts": 0,
"history": [],
"min": req.min_value,
"max": req.max_value,
})


return {"message": "Juego iniciado", "min": req.min_value, "max": req.max_value}


@app.get("/guess", response_model=GuessResponse, summary="Realiza un intento")
def make_guess(number: int = Query(..., description="Número que intentas adivinar", ge=-2147483648)):
"""Recibe un número y responde si está 'alto', 'bajo' o 'correcto'."""
with _lock:
if not _state["running"]:
raise HTTPException(status_code=400, detail="No hay un juego en curso. Llama a /start primero.")


secret = _state["secret"]
_state["attempts"] += 1
_state["history"].append(number)


if number < _state["min"] or number > _state["max"]:
# Allow guesses outside range but inform
pass


if number < secret:
result = "bajo"
elif number > secret:
result = "alto"
else:
result = "correcto"
_state["running"] = False


return GuessResponse(
result=result,
attempts=_state["attempts"],
last_guess=number,
history=list(_state["history"]),
)


@app.get("/status", response_model=StatusResponse, summary="Estado del juego")
def status():
"""Devuelve información resumida del juego en memoria (no revela el número secreto)."""
with _lock:
return StatusResponse(
running=_state["running"],
attempts=_state["attempts"],
min_value=_state["min"],
max_value=_state["max"],
history=list(_state["history"]),
)


@app.post("/restart", summary="Forzar reinicio del juego (sin parámetros)")
def restart():
with _lock:
_state.update({
"running": False,
"secret": None,
"attempts": 0,
"history": [],
"min": 1,
"max": 100,
})
return {"message": "Juego reiniciado. Llama a /start para comenzar otro."}


# Root info
@app.get("/", summary="Página raíz")
def root():
return {"message": "Adivina el Número API — usa /docs para la documentación interactiva"}