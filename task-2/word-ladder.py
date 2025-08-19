# Transform a start word into an end word by changing one letter at a time,
# ensuring each intermediate word exists in a dictionary. Use BFS to find
# the shortest transformation sequence.
#
# Example:
# start = 'hit', end = 'cog',
# dictionary = {'hot','dot','dog','lot','log','cog'}
# Expected Output: ['hit', 'hot', 'dot', 'dog', 'cog']

from collections import deque

def word_ladder(start, end, dictionary):
    dictionary.add(end)  # ensure end word is in dictionary
    queue = deque([[start]])  # queue holds paths

    while queue:
        path = queue.popleft()
        word = path[-1]

        if word == end:
            return path  # found shortest path

        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]
                if new_word in dictionary:
                    queue.append(path + [new_word])
                    dictionary.remove(new_word)  # avoid revisits
    return []

# Example usage:
print(word_ladder("hit", "cog", {"hot","dot","dog","lot","log","cog"}))
# Output: ['hit', 'hot', 'dot', 'dog', 'cog']
