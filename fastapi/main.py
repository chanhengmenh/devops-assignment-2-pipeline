from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "FastAPI CI/CD Pipeline Active. This is the GET endpoint."}

# SEARCH API
@app.get("/search")
def search():
    return HTMLResponse("<html><body>INSIDE SEARCH API..</body></html>")

# VIEW API
@app.get("/view")
def view():
    return HTMLResponse("<html><body>INSIDE VIEW API..</body></html>")

# LOGIN API
@app.post("/login")
def login():
    return HTMLResponse("<html><body>INSIDE LOGIN API..</body></html>")


# UPDATE API
@app.put("/updateprofile")
def update_profile():
    return HTMLResponse("<html><body>INSIDE UPDATE PROFILE API..</body></html>")

# DELETE API
@app.delete("/del")
def delete():
    return HTMLResponse("<html><body>INSIDE DELETE API..</body></html>")


# NEW VIEW API
@app.get("/new_view")
def new_view():
    return HTMLResponse("<html><body>INSIDE NEW VIEW API..</body></html>")


# NEW POST API
@app.post("/new_post")
def new_post():
    return HTMLResponse("<html><body>INSIDE NEW POST API..</body></html>")