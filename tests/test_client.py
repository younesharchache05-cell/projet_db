from src.client import Client
from src.article import Article

def test_creation_client():
    c = Client(1, 'Alice', 'alice@email.com')
    assert c.nom == 'Alice'
    assert c.article_achete is None
