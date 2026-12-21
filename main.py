from fastapi import FastAPI,HTTPException
from enum import IntEnum
from typing import List,Optional
from pydantic import BaseModel,Field
# Initialize the FastAPI application instance.
app = FastAPI()

# Priority levels using IntEnum so OpenAPI/JSON exposes integer values (1 = highest).
class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1

# Shared required fields and validation rules for todo creation and responses.
class TodoBase(BaseModel):
    todo_name: str=Field(...,min_length=3,max_length=512,description="todo_name")
    todo_description: str=Field(...,description="todo_description")
    priority: Priority= Field(default=Priority.LOW,description="priority")

# Input schema for POST requests; todo_id is generated server-side.
class TodoCreate(TodoBase):
    pass

# Response/entity schema including the unique server-assigned identifier.
class Todo(TodoBase):
    todo_id: int=Field(...,description="Unique todo_id")

# Partial update schema; Optional fields allow updating a subset of attributes.
class TodoUpdate(BaseModel):
    todo_name: Optional[str]=Field(None,min_length=3,max_length=512,description="todo_name")
    todo_description: Optional[str]=Field(None,description="todo_description")
    priority: Optional[Priority]= Field(None,description="priority")


# In-memory store simulating a database table for demo purposes.
all_todos = [
    Todo(todo_id=1, todo_name="Clean house", todo_description="Cleaning the house thoroughly", priority=Priority.HIGH),
    Todo(todo_id=2, todo_name="Sports", todo_description="Going to the gym for workout", priority=Priority.MEDIUM),
    Todo(todo_id=3, todo_name="Read", todo_description="Read chapter 5 of the book", priority=Priority.LOW),
    Todo(todo_id=4, todo_name="Work", todo_description="Complete project documentation", priority=Priority.MEDIUM),
    Todo(todo_id=5, todo_name="Study", todo_description="Prepare for upcoming exam", priority=Priority.LOW),
]


# Fetch a single todo by path parameter todo_id.
@app.get('/todos/{todo_id}',response_model=Todo)#path parameter
def get_todo(todo_id: int):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            return todo
    raise HTTPException(status_code=404,detail=f"Todo with id:{todo_id} not found")

# List todos with an optional query parameter to limit the first N items.
@app.get('/todos',response_model=List[Todo])
def get_todos(first_n: int=None):
    if first_n:
        return all_todos[:first_n]
    else:
        return all_todos

# Create a new todo, assign the next incremental ID, and append to the store.
@app.post('/todos',response_model=Todo)
def create_todo(todo: TodoCreate):
    # Compute next ID from the current max (consider default=0 if list can be empty).
    new_todo_id=max(todo.todo_id for todo in all_todos)+1
    new_todo=Todo(todo_id=new_todo_id,todo_name=todo.todo_name,todo_description=todo.todo_description,priority=todo.priority)
    all_todos.append(new_todo)
    return new_todo

# Update an existing todo using partial fields sent in the request body.
@app.put('/todos/{todo_id}',response_model=Todo)
def update_todo(todo_id: int, updated_todo: TodoUpdate):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            # Keep only fields explicitly provided in the JSON payload to avoid overwriting with None.
            updated_data=updated_todo.model_dump(exclude_unset=True)
            # Dynamically apply each provided field to the matching Todo instance.
            for key,value in updated_data.items():
                setattr(todo,key,value)
            return todo
    raise HTTPException(status_code=404,detail="Todo not found")

@app.delete('/todos/{todo_id}',response_model=Todo)
def delete_todo(todo_id: int):
    # Delete a todo by index and return the removed item for confirmation.
    for index,todo in enumerate(all_todos):
        if todo.todo_id == todo_id:
            deleted_todo = all_todos.pop(index)
            return deleted_todo
    raise HTTPException(status_code=404,detail="Todo not found")
