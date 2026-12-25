async def show_requests(route):
    request = route .request
    if request.resource_type == "image":
        await route.abort()
    elif request.method == "POST":
        print("POST request:", request.headers)
        await route.continue_()
    else:
        await route.continue_()