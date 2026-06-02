import asyncio

async def server(file_name):
    print(f"Server: trazim info za fajl '{file_name}'...")
    await asyncio.sleep(2)
    return f"File '{file_name}' found "

async def middleware(file_name):
    print("Middleware: proveravam fajl sistem...")
    await asyncio.sleep(1)

    print("Middleware: saljem zahtev serveru...")
    response = await server(file_name)

    return response

async def client():
    print("Klijent:saljem  zahtev middleware..")

    task = asyncio.create_task(middleware("primer.txt"))


    for i in range(3):
        print("Klijent nastavlja rad..")
        await asyncio.sleep(0.5)

    response = await task

    print("Klijent: stigao je odgovor ")
    print("Odgovor:", response)

asyncio.run(client())