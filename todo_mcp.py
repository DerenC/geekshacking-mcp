from fastmcp import FastMCP
from todo_db import TodoDB
from typing import Annotated, NamedTuple

todo_db = TodoDB()
# todo_db.sample_data()

class Todo(NamedTuple):
    filename: Annotated[str, "Source file containing the #TODO"]
    text: Annotated[str, "Specifies the TODO the user want to input"]
    line_num: Annotated[int, "Specifies which line number the user wants to go to"]

mcp = FastMCP("TODO-MCP")

# Tools
@mcp.tool(
    name='tool_add_todo',
    description='Add a single #TODO text to a source file'
)
def add_todo(
    filename: Annotated[str, "Source file containing the #TODO"],
    text: Annotated[str, "Specifies the TODO the user want to input"],
    line_num: Annotated[int, "Specifies which line number the user wants to go to"]
):
    return todo_db.add(filename, text, line_num)

@mcp.tool(
    name='tool_add_todos',
    description='Add multiple #TODO text to a source file'
)
def add_todos(
    todos: list[Todo]
):
    for todo in todos:
        todo_db.add(todo[0], todo[1], todo[2])
        # todo_db.add(*todo)
    return len(todos)

# Resource
@mcp.resource(
    name="resource_get_todos_for_file",
    description="Get all todos from a file. Returns an empty array if source file does not exists or there are no #TODO in the file",
    uri="todo://{filename}/todo"    # This is used to identify the resource. The filename matches and is obtained from the function parameter
)
def get_todos_for_file(
    filename: Annotated[str, "Source file containing the #TODO"]
) -> list[str]:
    todos = todo_db.get(filename)
    return [ text for text in todos.values() ]

def run():
    mcp.run()

if __name__ == "__main__":
    run()
