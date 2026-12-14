from langchain_mcp_adapters.client import MultiServerMCPClient
#it supports multiple servers

from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client = MultiServerMCPClient(
        { # Dictionary of all defined servers along with configuarations
            
            "math":{
                "command":"python", #the command to run the server, it could be uv as well if using uvicorn
                "args":["mathserver.py"], # server file name. Since right now its in same directory, so giving only file name, but if another folder, give proper path to access that server file
                "transport":"stdio"
            },
            "weather":{
                "url": "http://127.0.0.1:8001/mcp", #ensure the server is running on this url locally, u can do it by running "python weather.py"
                  # "/mcp" is added by us in the end of that local host url to get exactly where our mcp is running in this hostd url

                "transport":"streamable-http" #should be consistent with the defined transport type in the server file
            }
            
        }
    )
    tools = await client.get_tools() #to get info of all tools defined above 
    #the client in this client.get() is same object as defined above, it holds all the server configurations and can be used to interact with them
    model = ChatGroq(model = "openai/gpt-oss-20b")
    agent = create_agent(
        model,tools
    )
    math_response = await agent.ainvoke(
        {"messages":[{"role":"user","content":"What is (2x10)+6"}]}
    )
    print("Math Response:", math_response["messages"][-1].content)

    weather_response = await agent.ainvoke(
        {"messages":[{"role":"user","content":"What is the weather in karachi today?"}]}
    )
    print("Weather Response:", weather_response["messages"][-1].content)

asyncio.run(main()) #this will run main func, main function will invoke the mcp and interact with the defined servers


