import asyncio, fastapi, uvicorn, llmf, json, uuid
from fastapi import FastAPI, HTTPException, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse
from llmf import LLMF

llm = LLMF()
app = FastAPI()

async def update_models():
	print("Checking model statuses...")
	try:
		await llmf.models.check()
		return True
	except:
		return False
	
@app.get("v1/update_models")
async def update():
	result = await update_models()
	
	return {
		"status": True
	}

@app.get("/v1/models")
async def list_models():  
    return {
        "object": "list",
        "data": [
            {
                "id": m.name,
                "object": "model",
                "created": 0,
                "owned_by": "local",
            }
            for m in llmf.models.list() if m.alive
        ],
    }
    
@app.get("/v1")
async def request_ai(request: str, model: str):
    
    mod = []
    for m in llmf.models.list():
        if m.alive:
            mod.append(m.name)
            
    if model in mod:
        response = await run_in_threadpool(
            llmf.chat, request, model=model
        )
        
        text = str(response)
        
        return {"message": text}
        
    else:
        raise HTTPException(
            404, f"Не найдена модель: {model}. Перейдите по эндпоинту /models."
        )
		
@app.post("/v1/chat/completions")
async def openai_chat(request: Request):
    body = await request.json()

    model = body.get("model")
    messages = body.get("messages") or []

    if not model:
        raise HTTPException(
            400, "Не указана модель."
        )
    if not messages:
        raise HTTPException(
            400, "Не отправлено сообщение для ии-модели."
        )

    try:
        response = await run_in_threadpool(
            llm.chat.completions.create,
            model=model,
            messages=messages,
        )
    except Exception as excp:
        raise HTTPException(
            500, f"Неизвестная ошибка: {excp}"
        )

    return {
        "id": f"{uuid.uuid4().hex}",
        "object": "chat.completion",
        "created": 0,
        "model": response.model,
        "choices": [{
            "index": 0,
            "message": {
                "role": "assistant",
                "content": response.choices[0].message.content
            },
            "finish_reason": "stop"
        }],
        "usage": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0
        },
    }
		
if __name__ == "__main__":
    asyncio.run(update_models())
    uvicorn.run("main:app", host="0.0.0.0", port=1111)