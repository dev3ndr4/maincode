from fastapi import FastAPI

app = FastAPI(title="Full-Stack Showcase API")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/")
async def root():
    return {"message": "Welcome to the Full-Stack Showcase API"}
