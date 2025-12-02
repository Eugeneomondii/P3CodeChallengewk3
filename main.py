from author import Author
from magazine import Magazine

author1 = Author("Eugene Omondi")
mag1 = Magazine("TechWorld", "Technology")

article1 = author1.write_article(mag1, "AI Revolution")

print("Articles by Author:", author1.articles())
print("Magazines by Author:", author1.magazines())
print("Mag Articles:", mag1.articles())
print("Magazine Authors:", mag1.authors())
print("Article Titles:", mag1.article_titles())
