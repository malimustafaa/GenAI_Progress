from mcp.server.fastmcp import FastMCP 
mcp = FastMCP("math") #math is a server name we are building



@mcp.tool()
def add(a: int, b: int) -> int:
    """_summary_
    Add two numbers."""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


#the transport = "stdio" argument tells the server to:

#use standard input / output (stdin and stdout) to recieve and respond to tool function calls

if __name__ == "__main__":
    mcp.run(transport="stdio")