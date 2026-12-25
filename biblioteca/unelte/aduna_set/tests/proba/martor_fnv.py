# Martorul amprentei din aduna_set: FNV-1a pe 64 de biți (algoritm public) peste sămânță (8 octeți LE) + id.
import sys
def amprenta(seed, id_):
    h = 0xcbf29ce484222325
    for b in int(seed).to_bytes(8, 'little') + id_.encode():
        h ^= b
        h = (h * 0x100000001b3) % (1 << 64)
    return h
if __name__ == '__main__':
    print(hex(amprenta(sys.argv[1], sys.argv[2])))
