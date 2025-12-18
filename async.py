# Async
# Tasks run concurrently
# While one task is waiting, the other runs

# Without async:       [Task1 wait][Task2 wait]
# With async:          [Task1 wait][Task2 run while Task1 waits]

import asyncio
import time

async def download(file):
    print(f"{file} started")
    await asyncio.sleep(2)  # non-blocking I/O
    print(f"{file} finished")

async def main():
    await asyncio.gather(download("File-1"), download("File-2"))

start = time.time()
asyncio.run(main())
end = time.time()

print("Total time:", end - start)

# while using async we can make the thread with more tasks to shift and process the task but without async it takes more time and remain threads stays idle