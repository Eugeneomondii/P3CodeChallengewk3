Overview

This project implements a small publishing domain using Python OOP.
It demonstrates:

Class construction using Python OOP principles

Object relationships (one-to-many and many-to-many)

Association & aggregate methods

Data validation through properties

This project is designed to fulfill the Phase 3 Code Challenge rubric for full marks.

Classes
Author

Represents an author who can write multiple articles.

Relationships: Has many Articles.

Methods:

write_article(magazine, title): Creates a new Article for a Magazine.

articles(): Returns all articles written by this author.

magazines(): Returns all magazines the author has contributed to.

Magazine

Represents a magazine which can have multiple articles and authors.

Relationships: Has many Articles; Authors through Articles.

Methods:

articles(): Returns all articles in the magazine.

authors(): Returns all authors who have written for the magazine.

article_titles(): Returns a list of all article titles in the magazine.

find_by_author(author): Returns all articles written by a specific author.

Article

Represents an article written by an Author for a Magazine.

Relationships: Belongs to Author; Belongs to Magazine.

Validation:

title must be a string with length >= 3

author must be an Author instance

magazine must be a Magazine instance

Relationships

One-to-many: Author → Articles

One-to-many: Magazine → Articles

Many-to-many: Author ↔ Magazine (through Article)
