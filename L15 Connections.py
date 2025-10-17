graph = {
    "1" : ["2","3"],
    "2" : ["3","4"],
    "3" : ["1","2"],
    "4" : ["2","3"],
    "5" : ["6","7"],
    "6" : ["5","7"],
    "7" : ["5","6"],
    "8" : ["9"],
    "9" : ["8"],
    "10" : ["10"]
}

component = []
count = 0

def dfs(graph, source): # depth first searching
    visited = set()
    stack = [source]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            component.append(node)
            print(node)
            for neighbour in reversed(graph.get(node, [])):
                stack.append(neighbour)

for item in graph:
    if item not in component:
        print("new connnection")
        count +=1
        dfs(graph,item)

print(f"There are {count} connections")
