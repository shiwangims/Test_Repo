import asyncio
import time

async def fetch_data_async(id, delay):
    print(f"Start Task {id}")
    await asyncio.sleep(delay)  # Yields control back to the event loop
    print(f"End Task {id}")

async def main():
    start = time.time()
    # Schedule both tasks to run concurrently
    await asyncio.gather(
        fetch_data_async(1, 2),
        fetch_data_async(2, 3)
    )
    print(f"Total time: {time.time() - start:.2f} seconds")

asyncio.run(main())
# Output Total time: 3.00 seconds (The duration of the longest task)
