# Compress a sentence by replacing each unique word with an integer ID.
#
# Example:
# 'the cat sat on the mat'
# Expected Output:
# encoded = [1,2,3,4,1,5],
# mapping = {1:'the',2:'cat',3:'sat',4:'on',5:'mat'}

def compress_sentence(sentence):
    words = sentence.split()
    mapping = {}
    encoded = []
    next_id = 1

    for word in words:
        if word not in mapping.values():
            mapping[next_id] = word
            encoded.append(next_id)
            next_id += 1
        else:
            # find key by value
            for k,v in mapping.items():
                if v == word:
                    encoded.append(k)
                    break
    return encoded, mapping

# Example usage:
encoded, mapping = compress_sentence("the cat sat on the mat")
print(encoded)   # [1, 2, 3, 4, 1, 5]
print(mapping)   # {1:'the', 2:'cat', 3:'sat', 4:'on', 5:'mat'}
