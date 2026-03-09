from fastapi import FastAPI

# Create the FastAPI application instance
app = FastAPI()

# Root endpoint used to verify that the API is running
@app.get("/")
def read_root():
    return {"message": "DevSecOps pipeline working"}