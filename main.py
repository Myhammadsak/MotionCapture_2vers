import asyncio
import sys
import sqlite3

try:
    
    SCRIPTS = [
        'left_camera.py',
        'right_camera.py',
        'the_front_camera.py'
    ]

    async def waiter(sc, p):
        await p.wait()
        return sc, p

    async def main():
        waiters = []
        userId = 1

        for sc in SCRIPTS:
            p = await asyncio.create_subprocess_exec(
                sys.executable, 
                sc, 
                str(userId)
            )
            print('Started', sc)
            waiters.append(asyncio.create_task(waiter(sc, p)))

        while waiters:
            done, waiters = await asyncio.wait(waiters, return_when=asyncio.FIRST_COMPLETED)
            for w in done:
                sc, p = await w
                print('Done', sc)


    if __name__ == "__main__":
        asyncio.run(main())

except Exception as e:
    print(f"Произошла ошибка: {e}")