import ssl
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from components.health import health_router
from components.predict import predict_router

# Temporary fix for downloading models if needed
ssl._create_default_https_context = ssl._create_unverified_context

app = FastAPI(
    title="DrishtiNod AI",
    description="Backend for Real-Time Head Movement Detection in ISL",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Connect to any frontend locally
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(predict_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
