# Group sentences that are anagrams of each other, ignoring spaces and punctuation.
#
# Example:
# ['Listen to me', 'Enlist to me', 'The eyes', 'They see']
# Expected Output:
# [['Listen to me', 'Enlist to me'], ['The eyes', 'They see']]

import re
from collections import defaultdict

def group_anagrams(sentences):
    groups = defaultdict(list)
    for sentence in sentences:
        # normalize: remove non-letters, lowercase, sort
        normalized = ''.join(sorted(re.sub(r'[^a-z]', '', sentence.lower())))
        groups[normalized].append(sentence)
    return list(groups.values())

# Example usage:
print(group_anagrams(['Listen to me', 'Enlist to me', 'The eyes', 'They see']))
# Output: [['Listen to me', 'Enlist to me'], ['The eyes', 'They see']]
