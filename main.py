import math

class VectorCompare:
    def concordance(self, document):
        if not isinstance(document, str):
            raise ValueError("Supplied argument should be of type str")

        con = {}
        for word in document.split():
            con[word] = con.get(word, 0) + 1
        return con

    def magnitude(self, concordance):
        if not isinstance(concordance, dict):
            raise ValueError("Supplied argument should be of type dict")

        total = 0
        for count in concordance.values():
            total += count ** 2
        return math.sqrt(total)

    def relation(self, concordance1, concordance2):
        if not isinstance(concordance1, dict):
            raise ValueError("Supplied argument 1 should be of type dict")
        if not isinstance(concordance2, dict):
            raise ValueError("Supplied argument 2 should be of type dict")

        topvalue = 0
        for word, count in concordance1.items():
            if word in concordance2:
                topvalue += count * concordance2[word]

        denom = self.magnitude(concordance1) * self.magnitude(concordance2)
        return topvalue / denom if denom != 0 else 0


v = VectorCompare()

documents = {
    0: """At Scale You Will Hit Every Performance Issue I used to think I knew a bit about performance scalability...""",
    1: """Richard Stallman to visit Australia Im not usually one to promote events...""",
    2: """MySQL Backups Done Easily One thing that comes up a lot on sites like Stackoverflow...""",
    3: """Why You Shouldnt roll your own CAPTCHA At a TechEd I attended...""",
    4: """The Great Benefit of Test Driven Development Nobody Talks About...""",
    5: """Setting up GIT to use a Subversion SVN style workflow Moving from Subversion...""",
    6: """Why CAPTCHA Never Use Numbers 0 1 5 7 Interestingly this sort of question pops up..."""
}

index = {
    i: v.concordance(documents[i].lower())
    for i in documents
}

searchterm = input("Enter Search Term: ")
search_vec = v.concordance(searchterm.lower())

matches = []

for i in index:
    relation = v.relation(search_vec, index[i])
    if relation > 0:
        matches.append((relation, documents[i][:100]))

matches.sort(reverse=True)

for score, preview in matches:
    print(score, preview)
