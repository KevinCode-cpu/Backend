from random import randrange
from typing import Optional
from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import time
app = FastAPI()

class Post(BaseModel): # BaseModel is used to define the structure of request body
    title:str
    content: str
    published: bool = True
    rating: Optional[int] = None # means if user dont provide rating then also it will show none


my_posts = [{"title":"name", "content":"satyam", "id": 1},{"title":"college", "content":"BIT mesra", "id": 2},{"title":"branch", "content":"aiml", "id": 3}]

@app.get("/") # decorator for GET requests to the root URL
async def read_root():
    return {"Hello": "World"}
 
 # @app first me jo hai wo pehel show hoga : ORDER MATTER 
  
@app.get("/posts") # also write  /posts in url to see posts
def func():
    return {"data":my_posts}

# @app.post("/createposts") # also write  /createposts in url to see posts
# def func1(payload : dict = Body(...)):
#     print(payload)
#     return {"message":"successfully created post"}
    
# @app.post("/createposts") # also write  /createposts in url to see posts
# def func1(new_post : Post):
#     print(new_post) # we can use new_post.title , new_post.content, new_post.published individually
#   #  print(new_post.dict()) # to convert pydantic model to dictionary
#     return {"data":new_post}

@app.post("/createposts") # to add new posts in my_posts
def func1(post : Post, status_code=status.HTTP_201_CREATED):
    post_dict = post.dict()
    post_dict['id'] = randrange(1,10000) 
    my_posts.append(post_dict)
    print(my_posts)
    return {"data":post_dict}

@app.get("/posts/latest")
def get_latest_post():
    var = my_posts[len(my_posts)-1]
    return {"latest_post": var}

@app.get("/posts/{id}")
def get_post(id: int, response: Response): 
    for item in my_posts:
        if item["id"] == id:
            return {"post_details": item}
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")
    return {"error": "post not found"}

@app.delete("/posts/{id}")
def delete_post(id: int):
    for index, item in enumerate(my_posts):
        if item["id"] == id:
            my_posts.pop(index)
        if index == None: # mean if we dont find the index, this condition will happen at the end
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} dosen't exist")
    return {"message": f"post with id: {id} has been deleted"}

@app.put("/posts/{id}") # to update a post
def update_post(id: int, post: Post):
    for index, item in enumerate(my_posts):
        if index == None: 
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} dosen't exist")
        if item["id"] == id:
            post_dict = post.dict()
            post_dict['id'] = id
            my_posts[index] = post_dict
            return {"data": my_posts[index]}
    print(post)
    


