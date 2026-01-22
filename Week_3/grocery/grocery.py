grocery_list = {}
count = 1
while True:
    try:
        item = input().lower()
    except KeyError:
        pass
    except EOFError:
        dictionary_sort = dict(sorted(grocery_list.items()))
        for food in dictionary_sort:
            print(dictionary_sort[food], food.upper())
        break
    if item in grocery_list:
        new_count = grocery_list[item] + 1
        grocery_list.update({item:new_count})
    else:
        grocery_list.update({item:count})

