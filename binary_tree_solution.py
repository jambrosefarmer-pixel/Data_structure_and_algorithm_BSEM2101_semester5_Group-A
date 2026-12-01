from collections import deque
import os

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def build_perfect_tree(num_levels):
    """Builds a perfect binary tree like the image."""
    if num_levels <= 0:
        return None
    
    total_nodes = (2 ** num_levels) - 1
    nodes = [Node(i) for i in range(1, total_nodes + 1)]
    
    for i in range(total_nodes):
        left_index = 2 * i + 1
        right_index = 2 * i + 2
        
        if left_index < total_nodes:
            nodes[i].left = nodes[left_index]
        if right_index < total_nodes:
            nodes[i].right = nodes[right_index]
            
    return nodes[0]

def print_tree(root):
    """Prints a visual representation of the tree in the terminal."""
    if not root:
        return

    def get_height(node):
        if not node: return 0
        return max(get_height(node.left), get_height(node.right)) + 1

    h = get_height(root)
    max_width = (2 ** h) * 2 
    
    queue = deque([(root, max_width // 2, 0)])
    lines = {} 

    while queue:
        node, x, level = queue.popleft()
        
        if level not in lines:
            lines[level] = {}
            
        lines[level][x] = str(node.value)
        
        offset = max_width // (2 ** (level + 2))
        
        if node.left:
            queue.append((node.left, x - offset, level + 1))
            if level + 1 not in lines: lines[level + 1] = {}
            lines[level + 1][x - offset // 2] = '/'
            
        if node.right:
            queue.append((node.right, x + offset, level + 1))
            if level + 1 not in lines: lines[level + 1] = {}
            lines[level + 1][x + offset // 2] = '\\'

    for level in sorted(lines.keys()):
        row_chars = lines[level]
        if not row_chars: continue
        
        max_x = max(row_chars.keys())
        line_str = [' '] * (max_x + 2)
        
        for x, char in row_chars.items():
            line_str[x] = char
            
        print("".join(line_str))

# --- Traversals ---
def pre_order(node, result=None):
    if result is None: result = []
    if node:
        result.append(node.value)
        pre_order(node.left, result)
        pre_order(node.right, result)
    return result

def in_order(node, result=None):
    if result is None: result = []
    if node:
        in_order(node.left, result)
        result.append(node.value)
        in_order(node.right, result)
    return result

def post_order(node, result=None):
    if result is None: result = []
    if node:
        post_order(node.left, result)
        post_order(node.right, result)
        result.append(node.value)
    return result

def level_order(root):
    if not root: return []
    result = []
    queue = deque([root])
    while queue:
        current = queue.popleft()
        result.append(current.value)
        if current.left: queue.append(current.left)
        if current.right: queue.append(current.right)
    return result

# --- Main Execution Loop ---
def main():
    while True:
        # Clear the terminal screen (works on Windows and Mac/Linux)
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print("=== Binary Tree Traversal ===")
        print("(Type 'q' at any prompt to quit)")
        
        user_input = input("Enter the number of levels (Try 4 or 5 for best visuals): ").strip().lower()
        
        if user_input == 'q':
            print("Goodbye!")
            break
            
        try:
            levels = int(user_input)
            if levels < 1: raise ValueError
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            input("Press Enter to try again...")
            continue
            
        print(f"\nBuilding a tree with {levels} levels...\n")
        root = build_perfect_tree(levels)
        
        print_tree(root)
        
        print("\n--- Traversals ---")
        print("Pre-order:  ", pre_order(root))
        print("In-order:   ", in_order(root))
        print("Post-order: ", post_order(root))
        print("Level-order:", level_order(root))
        
        # Ask to continue or exit
        print("\n" + "="*40)
        again = input("Press Enter to run again, or type 'q' to quit: ").strip().lower()
        if again == 'q':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()