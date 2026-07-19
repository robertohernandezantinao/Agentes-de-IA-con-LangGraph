import arxiv

client = arxiv.Client()

search = arxiv.Search(
    query="Python",
    max_results=1,
)

for articulo in client.results(search):
    print(articulo.title)
