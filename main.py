# from src.tools import web_search
from src.tools.tools import web_search,scrape_url



if __name__ == "__main__":
    results = web_search.invoke('latest news on AI research?')
    print(results)
    result_scrape_url = scrape_url.invoke('https://digestai.news/category/research')
    print(result_scrape_url)
