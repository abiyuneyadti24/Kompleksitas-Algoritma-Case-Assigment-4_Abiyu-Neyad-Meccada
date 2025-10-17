def tower_of_hanoi(n, source, destination, auxiliary):
    # Base case
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    
    # Step 1
    tower_of_hanoi(n - 1, source, auxiliary, destination)
    
    # Step 2
    print(f"Move disk {n} from {source} to {destination}")
    
    # Step 3
    tower_of_hanoi(n - 1, auxiliary, destination, source)


tower_of_hanoi(3, 'A', 'C', 'B')
