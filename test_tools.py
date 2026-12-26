
from tools import tools

print("\n========== TOOL TESTING ==========\n")

# Test 1: Calculator
print("TEST 1: CALCULATOR")
print(tools[1].invoke({
    "expression": "100 + 50 * 2"
}))

# Test 2: File Reader
print("\nTEST 2: FILE READER")
print(tools[2].invoke({
    "filename": "example.txt"
}))

# Test 3: Web Search
print("\nTEST 3: WEB SEARCH")
print(tools[0].invoke({
    "query": "What is artificial intelligence?"
}))
