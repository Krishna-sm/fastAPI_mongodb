from fastapi import FastAPI 
from TodoModel import TodoModel,todoHelper
from Database import mongo_db
app = FastAPI()
from bson import ObjectId

# create collection 

TodoCollection = mongo_db['Todo']





@app.get("/")
async def indexView():
    data =  await TodoCollection.find().to_list(length=None)
    all_todos=[]
    for todo in data:
        all_todos.append(todoHelper(todo))
    # all_todos = [todoHelper(dict(todo)) for todo in data ]
    return all_todos




@app.post("/create")
async def createView(data:TodoModel):
    result= await TodoCollection.insert_one(dict(data))
    print(result)
    return {
        "msg":data
    }


@app.delete("/delete/{id}")
async def deleteById(id:str):
    data= await TodoCollection.find_one_and_delete({"_id":ObjectId(id)})
    print(data)
    return {
        "msg":"Todo Deleted "
    }


@app.put("/update/{id}")
async def updateByid(id:str,data:TodoModel):
    data= await TodoCollection.find_one_and_update({"_id":ObjectId(id)},{
        "$set":dict(data)
    })
    print(data)
    return {
        "msg":"Todo Updated "
    }
