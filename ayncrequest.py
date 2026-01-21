import asyncio
from curl_cffi.requests import AsyncSession

urls=[f"https://httpbin.org/get?i={i}" for i in range(1,11)]
urls1=[f"https://httpbin.org/post?i={i}" for i in range(1,11)]

async def fetch_all():
    async with AsyncSession() as session:
        tasks=[session.get(url) for url in urls]+[session.post(url,data={"Name":"Mr.B"}) for url in urls1]
        results=await asyncio.gather(*tasks)
        for r in results:
            print(r.json())


asyncio.run(fetch_all())