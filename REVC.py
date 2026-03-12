# Return the reverse & complement of a DNA string

def reverse_and_complement():
    with open("rosalind_revc.txt") as f:
        dataset = f.readline()
        new_dataset = []
        dataset = dataset[::-1]
        print(dataset)
        data_len = len(dataset)
        for x in range(1, data_len):
            letter = dataset[x]
            print(f"Processing {letter}")
            if letter == 'A':
                new_dataset.append("T")
            elif letter == 'C':
                new_dataset.append("G")
            elif letter == 'G':
                new_dataset.append("C")
            elif letter == 'T':
                new_dataset.append("A")
            else:
                print("ERR: Invalid dataset format provided. Only accepting 'A', 'C', 'G', and 'T'.")
        print(''.join(new_dataset))


reverse_and_complement()
