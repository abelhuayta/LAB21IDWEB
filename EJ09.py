import time, random, asyncio
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def consulta(n):
    t=random.randint(1,5)
    time.sleep(t)
    return t

async def consulta_async():
    t=random.randint(1,5)
    await asyncio.sleep(t)
    return t

inicio=time.time()
print([consulta(i) for i in range(3)], time.time()-inicio)

inicio=time.time()
with ThreadPoolExecutor() as e:
    print(list(e.map(consulta,range(3))), time.time()-inicio)

async def main():
    inicio=time.time()
    print(await asyncio.gather(consulta_async(),consulta_async(),consulta_async()), time.time()-inicio)
asyncio.run(main())

inicio=time.time()
with ProcessPoolExecutor() as e:
    print(list(e.map(consulta,range(3))), time.time()-inicio)
