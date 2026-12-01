# asyncio.create_task() schedules a coroutine to run as an asyncio task.

#  Running Multiple Tasks Using Asyncio

import asyncio

async def task1():
    print("task 1 started")
    await asyncio.sleep(4)
    print("task 1 completed")

async def task2():
    print("task 2 started")
    await asyncio.sleep(4)
    print("task 2 completed")


async def task3():
    print("task 3 started")
    await asyncio.sleep(1)
    print("task 3 completed")


async def main():

    t1=asyncio.create_task(task1())
    t2=asyncio.create_task(task2())

    await t1
    await t2



asyncio.run(main())




