class TowerOfHanoi:
    def __init__(self, n, source='A', auxiliary='B', destination='C'):
        self.n = n
        self.source, self.auxiliary, self.destination = source, auxiliary, destination
        # Pegs are stacks: top of stack = last element (smallest disk on top)
        self.pegs = {source: list(range(n, 0, -1)), auxiliary: [], destination: []}
        self.moves = []

    def solve(self, n=None, src=None, aux=None, dst=None):
        """Recursive solver — works for any start/end peg."""
        if n is None:
            n, src, aux, dst = self.n, self.source, self.auxiliary, self.destination
        if n == 1:
            self._move(src, dst)
            return
        self.solve(n - 1, src, dst, aux)
        self._move(src, dst)
        self.solve(n - 1, aux, src, dst)

    def _move(self, src, dst):
        disk = self.pegs[src].pop()        # pop from stack
        self.pegs[dst].append(disk)        # push onto stack
        self.moves.append((disk, src, dst))

    def reset(self):
        self.pegs = {self.source: list(range(self.n, 0, -1)),
                     self.auxiliary: [], self.destination: []}
        self.moves.clear()

    def display(self):
        """Pretty-print the three pegs."""
        width = self.n * 2 + 1
        for level in range(self.n - 1, -1, -1):
            row = []
            # FIXED: Access the actual lists inside self.pegs
            for peg_name in (self.source, self.auxiliary, self.destination):
                peg_stack = self.pegs[peg_name] 
                
                if level < len(peg_stack):
                    d = peg_stack[level]
                    row.append(('■' * int(d)).center(width))
                else:
                    row.append('|'.center(width))
            print('  '.join(row))
            
        print(f"  {'-'*width}  " * 3)
        # FIXED: The bottom labels are just the peg names
        print(f"  {self.source.center(width)}  {self.auxiliary.center(width)}  {self.destination.center(width)}")
        print()


def get_int(prompt, min_val=1, max_val=10):
    """Safely read an integer in range."""
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val <= val <= max_val:
                return val
            print(f"    Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("    That's not a number. Try again.")


def get_peg(prompt, valid_pegs):
    """Safely read a peg letter."""
    while True:
        val = input(prompt).strip().upper()
        if val in valid_pegs:
            return val
        print(f"    Choose one of {valid_pegs}.")


# ============ MODE 1: Auto-solve with full input ============
def auto_solve_mode():
    print("\n=== AUTO-SOLVE MODE ===")
    n     = get_int("Number of disks (1-10): ", 1, 10)
    src   = get_peg("Source peg (A/B/C): ", ['A', 'B', 'C'])
    dst   = get_peg("Destination peg (A/B/C): ", [p for p in 'ABC' if p != src])
    aux   = ({'A', 'B', 'C'} - {src, dst}).pop()

    h = TowerOfHanoi(n, src, aux, dst)
    print(f"\nSolving {n} disks from {src} → {dst} (aux: {aux})\n")
    h.solve()

    for i, (disk, s, d) in enumerate(h.moves, 1):
        print(f"  Move {i:>2}: disk {disk}  {s} → {d}")
        h.display()  # uncomment for a full animation-style walkthrough

    print(f" Solved in {len(h.moves)} moves (theoretical minimum: {2**n - 1}).")


# ============ MODE 2: Manual play (user enters moves) ============
def play_mode():
    print("\n=== PLAY MODE ===")
    n = get_int("Number of disks (2–5): ", 2, 5)
    h = TowerOfHanoi(n, 'A', 'B', 'C')
    h.display()

    max_moves = 2 ** n - 1
    print(f"Goal: move all disks from A to C. Max moves: {max_moves}. Type 'q' to quit.\n")

    for turn in range(1, max_moves + 1):
        print(f"--- Move {turn}/{max_moves} ---")
        mv = input("Your move (e.g. AB for A→B, or q to quit): ").strip().upper()
        if mv == 'Q':
            print("Quitting."); return

        if len(mv) != 2 or mv[0] not in 'ABC' or mv[1] not in 'ABC' or mv[0] == mv[1]:
            print("Invalid input. Format: two different peg letters (e.g. AC).\n")
            continue

        src, dst = mv[0], mv[1]
        if not h.pegs[src]:
            print(f"Peg {src} is empty.\n"); continue

        top = h.pegs[src][-1]
        if h.pegs[dst] and h.pegs[dst][-1] < top:
            print(f"Cannot place disk {top} on smaller disk {h.pegs[dst][-1]}.\n")
            continue

        h._move(src, dst)
        h.display()

        if h.pegs['C'] == list(range(n, 0, -1)):
            print(f" Solved in {turn} moves! (Minimum was {max_moves}.)")
            return

    print("Out of moves. Game over.")


# ============ MODE 3: Just ask for n and print the move sequence ============
def answer_mode():
    print("\n=== QUICK ANSWER MODE ===")
    n = get_int("How many disks? (1–20): ", 1, 20)
    h = TowerOfHanoi(n)
    h.solve()
    print(f"\nMinimum number of moves: {2**n - 1}\n")
    print("Move sequence:")
    for i, (d, s, t) in enumerate(h.moves, 1):
        print(f"  {i:>6}. disk {d}: {s} → {t}")
    if n > 10:
        print(f"\n(That's {len(h.moves):,} lines — try n ≤ 10 for a readable list.)")


# ============ MAIN MENU ============
def main():
    while True:
        print("\n" + "=" * 45)
        print("      TOWER OF HANOI — INTERACTIVE")
        print("=" * 45)
        print("  1. Auto-solve (choose disks + pegs)")
        print("  2. Play manually")
        print("  3. Quick answer (just move sequence)")
        print("  4. Quit")
        choice = input("Choose [1–4]: ").strip()

        if choice == '1': auto_solve_mode()
        elif choice == '2': play_mode()
        elif choice == '3': answer_mode()
        elif choice == '4':
            print("Goodbye "); break
        else:
            print("Enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()