def show_menu(menu_title,width,display_char,break_char,*options):
    print(f" {menu_title} ".center(width,display_char))
    print(break_char*width)

    for index,option in enumerate(options,1):
        print(f"{index}. {option}")
    print(break_char*width)
    