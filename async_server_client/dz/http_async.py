import asyncio

async def handle_client(reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
    try:
        data = await reader.read(100)
        message = data.decode()
        addr = writer.get_extra_info('name')

        print(f"Received {message!r} from {addr}")

        headers = message.split('\r\n')
        request_line = headers[0]
        path = request_line.split()[1]

        if path == '/first_page':
            filename = 'first_page.html'
            status = 'HTTP/1.1 200 OK'
        elif path == '/second_page':
            filename = 'second_page.html'
            status = 'HTTP/1.1 200 OK'
        else:
            filename = None
            status = 'HTTP/1.1 404 Not Found'

        if filename:
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            response = f"{status}\r\nContent-Type: text/html; charset=utf-8\r\n\r\n{content}"
        else:
            response = f"{status}\r\n\r\n<h1>Page Not Found</h1>"

        writer.write(response.encode())
        await writer.drain()

    except Exception as e:
        print(f"Error: {e}")

    finally:
        print("Closing connection")
        writer.close()
        await writer.wait_closed()

async def main():
    server = await asyncio.start_server(handle_client, '127.0.0.1', 9000)
    addr = server.sockets[0].getsockname()
    print(f"Serving on {addr}")

    async with server:
        await server.serve_forever()

if __name__ == '__main__':
    asyncio.run(main())
