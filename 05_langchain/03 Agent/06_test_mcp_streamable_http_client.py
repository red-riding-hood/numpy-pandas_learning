# pip install mcp
import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

async def streamablehttp_run():
    url = "http://127.0.0.1:8000/mcp"
    async with streamable_http_client(url=url) as (read,write,_):
        async with ClientSession(read,write) as session:
            
            # 初始化连接
            await session.initialize()

            # 获取可用工具
            tools = await session.list_tools()
            print(tools)
            print()
            
            # 调用工具
            call_res = await session.call_tool("add", {"a": 1, "b": 2})
            print(call_res)
            print()
            
            # 获取可用资源
            resources = await session.list_resources()
            print(resources)
            print()
            
            # 调用资源
            read_res = await session.read_resource("greeting://default")
            print(read_res)
            print()
            
            # 获取可用提示
            prompts = await session.list_prompts()
            print(prompts)
            print()
            
            # 调用提示
            get_res = await session.get_prompt("greet_user", {"name":"Jack"})
            print(get_res)
            print()
            
asyncio.run(streamablehttp_run())

'''
meta=None nextCursor=None tools=[Tool(name='add', title=None, description='', inputSchema={'properties': {'a': {'title': 'A', 'type': 'integer'}, 'b': {'title': 'B', 'type': 'integer'}}, 'required': ['a', 'b'], 'title': 'addArguments', 'type': 'object'}, outputSchema={'properties': {'result': {'title': 'Result', 'type': 'integer'}}, 'required': ['result'], 'title': 'addOutput', 'type': 'object'}, icons=None, annotations=None, meta=None, execution=None)]

meta=None content=[TextContent(type='text', text='3', annotations=None, meta=None)] structuredContent={'result': 3} isError=False

meta=None nextCursor=None resources=[Resource(name='get_greeting', title=None, uri=AnyUrl('greeting://default'), description='', mimeType='text/plain', size=None, icons=None, annotations=None, meta=None)]

meta=None contents=[TextResourceContents(uri=AnyUrl('greeting://default'), mimeType='text/plain', meta=None, text='Hello from static resource!')]

meta=None nextCursor=None prompts=[Prompt(name='greet_user', title=None, description='', arguments=[PromptArgument(name='name', description=None, required=True), PromptArgument(name='style', description=None, required=False)], icons=None, meta=None)]

meta=None description='' messages=[PromptMessage(role='user', content=TextContent(type='text', text='为Jack写一句友善的问候', annotations=None, meta=None))]

'''