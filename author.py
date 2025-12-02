class Author:
    def __init__(self, name):
        self.name = name
        self._articles = []

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value) == 0:
            raise ValueError("Name must be a non-empty string.")
        self._name = value

    def write_article(self, magazine, title):
        from article import Article
        article = Article(self, magazine, title)
        self._articles.append(article)
        return article
    
    def articles(self):
        return self._articles
    
    def magazines(self):
        return list({article.magazine for article in self._articles})