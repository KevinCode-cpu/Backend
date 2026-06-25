from random import randrange
from typing import Optional
from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import time

app = FastAPI()

class Post(BaseModel):
    title:str
    content: str
    published: bool = True
    rating: Optional[int] = None # means if user dont provide rating then also it will show none

while True:
    try:
        conn = psycopg2.connect(host='localhost', database='FastAPI', user='postgres', password='satyam', cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        print("database connection was successful")
        break
    except Exception as error:
        print(f"Database connection failed: {error}")
        time.sleep(2)
        
my_posts = [{"title":"name", "content":"satyam", "id": 1},{"title":"college", "content":"BIT mesra", "id": 2},{"title":"branch", "content":"aiml", "id": 3}]

@app.get("/") #
async def read_root():
    return {"Hello": "World"}
 
 # @app first me jo hai wo pehel show hoga : ORDER MATTER 
  
@app.get("/posts") # also write  /posts in url to see posts
def func():
    cursor.execute("SELECT * FROM posts")
    info = cursor.fetchall()
    print(info)
    return {"data":info}

@app.post("/createposts") # to add new posts in my_posts
def func1(post : Post, status_code=status.HTTP_201_CREATED):
    cursor.execute("INSERT INTO posts (title, content, published, rating) VALUES (%s, %s, %s, %s) RETURNING *", (post.title, post.content, post.published, post.rating))
    my_posts = cursor.fetchone()
    conn.commit() # for reflecting changes in our database
    return {"data": my_posts}

@app.get("/posts/{id}")
def get_post(id: int, response: Response):
    cursor.execute("SELECT * FROM posts WHERE id = %s", (str(id)))
    test_post = cursor.fetchone()
    if not test_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")
    return {"post_details": test_post}

@app.delete("/posts/{id}")
def delete_post(id: int):
    cursor.execute("DELETE FROM posts WHERE id = %s RETURNING *", (str(id)))
    deleted_post = cursor.fetchone()
    if not deleted_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} dosen't exist")
    conn.commit() # changes saved to database
    return {"message": f"post with id: {id} has been deleted"}

@app.put("/posts/{id}") # to update a post
def update_post(id: int, post: Post):
    cursor.execute("UPDATE posts SET title = %s, content = %s, published = %s, rating = %s WHERE id = %s RETURNING *", (post.title, post.content, post.published, post.rating, str(id)))
    updated_post = cursor.fetchone()
    if updated_post == None: 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} dosen't exist")
    conn.commit()
        
    return {"data": updated_post} 
