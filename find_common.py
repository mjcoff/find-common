import pandas

def common(list1, list2):
    commonWords = set(list1) & set(list2)
    print("\nCommon words:")
    print(list(commonWords))
    print("Number of common words:")
    print(len(commonWords))

def splitstr(string):
    splist = [x.strip() for x in string.split(',')]
    return splist

def manual():
    print("Enter the first list, with commas and spaces after each item\n")
    str1 = input()
    print("\nEnter the second list, with commas and spaces after each item\n")
    str2 = input()
    list1 = splitstr(str1)
    list2 = splitstr(str2)
    common(list1, list2)

def file():
    print("\nNote: files must be in the csv format, with two columns and without headings.\n")

    while True:
        path = input()
        try:
            datafile = pandas.read_csv(path, sep=',', header=None)
            break
        except:
            print("ERROR. Please try again.\n")
            
    data = pandas.DataFrame(datafile)
    print("Data preview:\n")
    print(data.head(n=10))

    list1 = data[0]
    list2 = data[1]
    common(list1, list2)
        
    
def main():
    print("*** Find common items ***")
    print("Select mode: m for manual entry, f for file (csv) entry, or q to quit\n")
    
    while True:
        mode = input()
        if mode == "m":
            print("\nManual entry\n")
            modeSelect = False
            manual()
            break
        elif mode == "f":
            print("\nFile entry\n")
            modeSelect= False
            file()
            break
        elif mode == "q":
            quit()
        else:
            print("Error: please enter either m for manual entry, or f for file entry\n")
            continue
    
main()
