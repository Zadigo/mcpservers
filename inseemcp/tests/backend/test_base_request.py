from backend.utils import BaseRequest


class SimpleRequest(BaseRequest):
    base_url = "https://jsonplaceholder.typicode.com/posts/1"


async def test_instanciation():
    instance = SimpleRequest()
    data = await instance()

    assert data is not None
    assert isinstance(data, dict)
