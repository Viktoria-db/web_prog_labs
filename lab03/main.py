import logging, time, uuid
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from .api import router
from .config import settings
from .db import Base, engine
app=FastAPI(title=settings.app_name,version="1.0.0",description="Лабораторный проект по веб-программированию")
app.include_router(router)
@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    request_id=request.headers.get("X-Request-ID")
    return JSONResponse(status_code=422,content={"code":"validation_error","message":"Request validation failed","details":exc.errors(),"request_id":request_id})
@app.middleware("http")
async def request_context(request:Request,call_next):
    request_id=request.headers.get("X-Request-ID",str(uuid.uuid4())); start=time.perf_counter()
    try:
        response=await call_next(request)
    except Exception:
        logging.exception("request failed",extra={"request_id":request_id}); return JSONResponse(status_code=500,content={"code":"internal_error","message":"Internal server error","request_id":request_id})
    response.headers["X-Request-ID"]=request_id; response.headers["X-Process-Time-Ms"]=str(round((time.perf_counter()-start)*1000,2)); return response
@app.on_event("startup")
def startup(): Base.metadata.create_all(bind=engine)
