# Tiny checkers engine

4 KB Python checkers engine (English draughts): bitboard move generation
with compulsory multi-jumps, negamax alpha-beta with iterative deepening
to a fixed 15,000-node budget, transposition table, killer + history
ordering, capture quiescence, and a material + piece-square + trade
evaluation. Deterministic: no clock, no randomness, so replays reproduce
every move. `main.py` is a zlib-compressed payload with a tiny unpacker;
the readable source it unpacks is the engine described above.
