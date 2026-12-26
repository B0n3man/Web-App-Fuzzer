import asyncio


lock = asyncio.Lock()

async def show_requests(route):
    async with lock:
        print("Request URL:", route.request.url)
        print("POST request:", route.request.post_data)
        await asyncio.to_thread(input, "Press Enter to continue this request...")
        await route.continue_()