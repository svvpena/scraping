import csv
import ast 
import collections

file_path = 'Web Scrape\\saved_multi_quotes.csv'  # Replace with your CSV file path

author_count = collections.Counter()
tags_count = collections.Counter()

with open(file_path, 'r') as file:
    reader = csv.reader(file)
    next(reader) #skip header
    
    for row in reader:
        author_count[row[1]] += 1

        tags=ast.literal_eval(row[2])   #convert the string patterned as list to list type
        for tag in tags:
            tags_count[tag] += 1

print('\nTop 3 Authors')
for author, count in author_count.most_common(3):
    print(f"{author} ({count})")

print('\nTop 5 Tags')
for tag, count in tags_count.most_common(5):
    print(f"{tag} ({count})")

print('\nAuthors with 1 quote')
author_with_one_quote = [author for author, count in author_count.items() if count == 1]
for one_quote in author_with_one_quote:
    print(one_quote)

#print('Author: count')
#for element, count in author_count.items():
#    print(f"{element}: {count}")

#print('Tag: count')
#for element, count in tags_count.items():
#    print(f"{element}: {count}")


##################################
#   version1    - find unique then insert to list
##################################
#unique_author=[]
#unique_tags=[]
#with open(file_path, 'r') as file:
#    reader = csv.reader(file)
#    next(reader) #skip header
#    
#    for row in reader:
#        author=row[1]
#        if author not in unique_author:
#            unique_author.append(author)
#        #    print(f'adding {author}')
#        #else:
#        #    print(f'skipping {author} as duplicate')
#
#    tags=ast.literal_eval(row[2])   #convert the string patterned as list to list type
#    for tag in tags:
#        if tag not in unique_tags:
#            unique_tags.append(tag)