node_num = int(input())
node_db = [[] for _ in range(node_num)]
main_node = node_db[0]

def add_numbers(num):
    global main_node
    main_node.append(num)

def lineup_numbers(checked_node):
    global main_node
    if len(checked_node) != len(main_node):
        checked_node.append(main_node[len(checked_node)])
    print(checked_node)
    # if checked_node[len(checked_node)+1] != main_node[len(checked_node)+1]:
    #     checked_node.append(main_node[len(checked_node)+1])

def check_numbers():
    global node_db
    smallest_length = 999999999

    for node in node_db[1:]:
        if len(node) <= smallest_length:
            smallest_length = len(node)

    return smallest_length

def main():
    global node_db
    while True:
        order = input()
        if "add" in order:
            _, num = order.split()
            add_numbers(num)
        if "sync" in order:
            _, checked_id = order.split()
            lineup_numbers(node_db[int(checked_id)])
        if "query" in order:
            print(check_numbers())

if __name__ == "__main__":
    main()