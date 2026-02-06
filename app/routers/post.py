from typing import Optional, List
from fastapi import  Response, status, HTTPException, Depends, APIRouter
from sqlalchemy import func
from sqlalchemy.orm import Session
from .. import models, schemas, oauth2
from ..database import get_db

router = APIRouter(prefix="/posts", tags=["Posts"])     

@router.get("/", response_model=List[schemas.PostOut])
def get_posts(
    db: Session = Depends(get_db), 
    current_user: int = Depends(oauth2.get_current_user),
    limit : int = 10, 
    skip: int = 0, 
    search: Optional[str] = ""):
    # results = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
    #     models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id)

    # cursor.execute("""SELECT * FROM posts """)
    # posts = cursor.fetchall()

    # posts = db.execute(
    #     'select posts.*, COUNT(votes.post_id) as votes from posts LEFT JOIN votes ON posts.id=votes.post_id  group by posts.id')
    # results = []
    # for post in posts:
    #     results.append(dict(post))
    # print(results)
    # posts = db.query(models.Post).filter(
    #     models.Post.title.contains(search)).limit(limit).offset(skip).all()
    
    posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    results = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).filter(models.Post.title.contains(search)).group_by(models.Post.id).limit(limit).offset(skip).all()
    
    # Transform the results into the expected response format
    formatted_results = [{"Post": post, "votes": votes} for post, votes in results]

    return formatted_results

    # sql_query = """select * from posts"""
    # cursor.execute(sql_query)
    # posts = cursor.fetchall()
    # print(posts)
    # return {"data": posts}

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_posts(post: schemas.PostCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    new_post = models.Post(owner_id=current_user.id, **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

    # sql_query = """INSERT INTO posts(title, content, published) VALUES (%s, %s, %s) RETURNING * """
    # try:
    #     # Your database operations here
    #     cursor.execute(sql_query, 
    #                (post.title, post.content, post.published))
    #     new_post = cursor.fetchone()
    #     conn.commit()
    # except Exception as e:
    #     print(f"An error occurred: {e}")
    #     # Rollback the transaction to reset the connection state
    #     conn.rollback()
    # return {"new_post": new_post}

@router.get("/{id}", response_model=schemas.PostOut)
def get_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # post = db.query(models.Post).filter(models.Post.id == id).first()
    post = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post not found for id {id}")
    return post

    # sql_query = """ SELECT * FROM posts WHERE id = %s"""
    # cursor.execute(sql_query, (str(id),))
    # post = cursor.fetchone()
    # if not post:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
    #                         detail=f"post not found for id {id}")
    #     response.status_code = status.HTTP_404_NOT_FOUND
    # return {"data": post}

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if post == None:
        raise(HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail = f"post not found for {id}"))
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="Not authorized to perform requested action")
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
    
    # sql_query = """DELETE from posts where id = %s RETURNING *"""
    # cursor.execute(sql_query, (str(id),))
    # deleted_post = cursor.fetchone()
    # conn.commit()

    # if deleted_post == None:
    #     raise(HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
    #                         detail = f"post not found for {id}"))

    # return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}")
def update_post(id: int, post: schemas.PostUpdate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    if post_query.first() == None:
        raise(HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = f"post not found for {id}"))
    if post_query.first().owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="Not authorized to perform requested action")
    post_query.update(post.dict(), synchronize_session=False)
    db.commit()
    return post_query.first()

    # sql_query = """UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *"""
    # cursor.execute(sql_query, (post.title, post.content, post.published, str(id)))
    # updated_post = cursor.fetchone()
    # conn.commit()
    

    # if updated_post == None:
    #     raise(HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = f"post not found for {id}"))
    # return {"data": updated_post}