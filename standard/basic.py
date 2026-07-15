from collections import OrderedDict

favorite_languages = OrderedDict()

favorite_languages['sharad'] = 'python'
favorite_languages['yash'] = 'c'
favorite_languages['harsh'] = 'c++'
favorite_languages['parth'] = 'java'
favorite_languages['pathu'] = 'javascripts'

for name , language in favorite_languages.items():
    print(name.title() + " favorite language is " + language.title())
