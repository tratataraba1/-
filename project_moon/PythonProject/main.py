from fastapi import FastAPI,Request,Response,Cookie
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from starlette.staticfiles import StaticFiles
import json
import pickle
import os

if os.path.exists('answers.txt'):
    answers = pickle.load(open('answers.txt','rb'))
else:
    answers = []

app = FastAPI()
app.mount("/html",StaticFiles(directory="html"),name="static")
templates = Jinja2Templates(directory="html")

@app.get("/")
async def get_index(request: Request,first_name: str | None = Cookie(default=None)):
    if first_name == None:
        return templates.TemplateResponse("index.html",context={"request":request})
    else:
        return templates.TemplateResponse("index.html",context={"request":request,"login":first_name})

@app.post("/sendForm")
async def send_form(request: Request,response: Response):
    form = await request.form()
    data_from_from = dict(form.items())
    data_from_from["time"]=[]
    bl_log_in = False
    response = templates.TemplateResponse("index.html",{"request":request,"response":response,"login":data_from_from["first_name"]})
    for arr in answers:
        if data_from_from["first_name"] == arr["first_name"] and data_from_from["password"] == arr["password"]:
            print("cool")
            bl_log_in = True
            break
        elif data_from_from["first_name"] == arr["first_name"]:
            return templates.TemplateResponse("sign_in.html",context={"request":request,"user":"Пользователь с таким именем уже есть"})
        elif data_from_from["password"] == arr["password"]:
            return templates.TemplateResponse("sign_in.html",context={"request":request,"user":"Пользователь с таким паролем уже есть"})
    if bl_log_in:
        response.set_cookie(key = "first_name",value = data_from_from["first_name"])
        response.set_cookie(key = "password",value = data_from_from["password"])
    else:
        response.set_cookie(key = "first_name",value = data_from_from["first_name"])
        response.set_cookie(key = "password",value = data_from_from["password"])
        answers.append(data_from_from)
        pickle.dump(answers,open('answers.txt','wb'))
    print(data_from_from)
    return response

@app.post("/shulte_time")
async def shulte_time(request: Request,first_name: str | None = Cookie(default=None)):
    data = await request.body()
    data = json.loads(data)
    print(data)
    print(answers)
    if first_name != None:
        for number, arr in enumerate(answers):
            if arr["first_name"] == first_name:
                answers[number]["time"].append(data['time'])
        pickle.dump(answers, open('answers.txt', 'wb'))






@app.get("/shulte")
async def get_shulte(request: Request,first_name: str | None = Cookie(default=None)):
    if first_name == None:
        return templates.TemplateResponse("shulte.html",context={"request":request})
    else:
        return templates.TemplateResponse("shulte.html",context={"request":request,"login":first_name})

@app.get("/test_1")
async def get_test_1(request: Request,first_name: str | None = Cookie(default=None)):
    if first_name == None:
        return templates.TemplateResponse("test_1.html",context={"request":request})
    else:
        return templates.TemplateResponse("test_1.html",context={"request":request,"login":first_name})

@app.get("/test_2")
async def get_test_2(request: Request,first_name: str | None = Cookie(default=None)):
    if first_name == None:
        return templates.TemplateResponse("test_2.html",context={"request":request})
    else:
        return templates.TemplateResponse("test_2.html",context={"request":request,"login":first_name})

@app.get("/test_3")
async def get_test_3(request: Request,first_name: str | None = Cookie(default=None)):
    if first_name == None:
        return templates.TemplateResponse("test_3.html",context={"request":request})
    else:
        return templates.TemplateResponse("test_3.html",context={"request":request,"login":first_name})

@app.get("/result")
async def get_answers(request: Request,first_name: str | None = Cookie(default=None)):
    if first_name == None:
        return templates.TemplateResponse("result.html",context={"request":request})
    else:
        arr_time = []
        min_time = "00:00:00"
        for num,arr in enumerate(answers):
            if arr["first_name"] == first_name:
                arr_time = answers[num]["time"]
        for i in arr_time:
            if min_time == "00:00:00":
                min_time = i
            elif int(min_time.split(":")[0]) <= int(i.split(":")[0]) and int(min_time.split(":")[1]) <= int(i.split(":")[1]) and int(min_time.split(":")[2]) <= int(i.split(":")[2]):
                min_time = i
        return templates.TemplateResponse("result.html",context={"request":request,"login":first_name,"time":min_time})

@app.get("/time_10")
async def time_10_get(request:Request, first_name: str | None = Cookie(default=None)):
    text_10 = ""
    arr_time = []
    for num,arr in enumerate(answers):
        if arr["first_name"] == first_name:
            arr_time = answers[num]["time"]
    for i in range(0,10) if len(arr_time) >= 10 else range(0,len(arr_time)): 
        text_10 = text_10 + "<p>"+ str(i + 1) +". " + arr_time[i] + "</p>"
    return {"time_10":text_10}

@app.get("/sign_in")
async def sign_in(request: Request):
    return templates.TemplateResponse("sign_in.html",context={"request":request})
# @app.get("/summarise/{a}/{b}")
# async def summarise(a: int, b: int):
#     return {"message":str(a+b)}