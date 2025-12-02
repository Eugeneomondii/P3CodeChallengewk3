class Magazine:
    def __init__(self, name, category):
        self.name = name
        self.category = category
        self._articles = []

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or len(value) < 2:
            raise ValueError("Magazine name must be a string of length >= 2")
        self._name = value

    @property
    def category(self):
        return self._category
    
    @category.setter
    def category(self, value):
        if not isinstance(value, str) or len(value) < 3:
            raise ValueError("Category must be a string of length >= 3")
        self._category = value

    def articles(self):
        return self._articles

    def authors(self):
        return list({article.author for article in self._articles})

    def article_titles(self):
        return [article.title for article in self._articles]

    def find_by_author(self, author):
        return [a for a in self._articles if a.author == author]
