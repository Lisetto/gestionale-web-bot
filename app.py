from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key="123456")

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

commesse = []
users = []

def is_logged(request):
    return request.session.get("user")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    if not is_logged(request):
        return RedirectResponse("/login")
    return templates.TemplateResponse("dashboard.html", {"request": request, "commesse": commesse})

@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
def login(request: Request, username: str = Form(...), password: str = Form(...)):
    if username == "admin" and password == "admin123":
        request.session["user"] = username
        return RedirectResponse("/", status_code=302)
    return RedirectResponse("/login", status_code=302)

@app.get("/commesse", response_class=HTMLResponse)
def list_commesse(request: Request):
    return templates.TemplateResponse("commesse_list.html", {"request": request, "commesse": commesse})

@app.get("/commesse/new", response_class=HTMLResponse)
def new_commessa(request: Request):
    return templates.TemplateResponse("commessa_form.html", {"request": request})

@app.post("/commesse/new")
def create_commessa(testo: str = Form(...)):
    commesse.append({"id": len(commesse)+1, "testo": testo})
    return RedirectResponse("/commesse", status_code=302)