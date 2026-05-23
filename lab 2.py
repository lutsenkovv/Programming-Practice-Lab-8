from dataclasses import dataclass         

@dataclass
class Vote:
    blockId: str
 
    def __hash__(self):
        return hash(self.blockId)
   
@dataclass
class Block:
    blockId: str
    view: int
 
with open('lab2.csv') as data:
    votes = set()
    blocks = []
    blocks2 = {}
    current_view = 0
    chain = []
    for line in data:
        recordType, blockId, vote, view = [s.strip() for s in line.split(',')]
        print(recordType, blockId, vote, view)
        if recordType == 'block':
            new_block = Block(blockId, int(view))
            blocks.append(new_block)
            blocks2[int(view)] = new_block
        elif recordType == 'vote':
            new_vote = Vote(vote)
            votes.add(new_vote)
        else:
            print('skip')
    for i in range(len(blocks2)):
        block_current = blocks2.get(current_view)
        if block_current and Vote(block_current.blockId) in votes:
            chain.append(block_current)
            current_view += 1
        else:
            break
          

print(chain)
# Checking
'''votes = set()
vote1 = Vote('0x12')
vote2 = Vote('0x34')
vote3 = Vote('0x12')
print(vote1 == vote2)
print(vote1 == vote3)
votes.add(vote1)
print('len(votes)', len(votes))
votes.add(vote2)
print('len(votes)', len(votes))
votes.add(vote3)
print('len(votes)', len(votes))

'''