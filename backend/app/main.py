from fastapi import FastAPI


app = FastAPI(
    title="Barber App API",
    description="API para gerenciamento de barbearia.",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}