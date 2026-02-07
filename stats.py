
def get_words_count(book):
    total={}
    for char in book:
        if total.get(char.lower()) : 
            total[char.lower()] = total[char.lower()] +1  
        else :
            total[char.lower()] = 1
    tot_list= []
    for obj,val in total.items() :
        tot_list.append({"char": obj, "num" :val })
    def sort_on(items):
        return items["num"]
    tot_list.sort(reverse=True, key=sort_on)
    return(tot_list)