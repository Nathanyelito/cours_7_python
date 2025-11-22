def exo_rappel():
    my_int = 9
    my_float = 9,1
    is_spicy = True
    is_sour = True
    is_salty = False
    do_i_like_v1 = (is_spicy or is_salty) and is_sour    #True
    do_i_like_v2 = (is_spicy + is_salty) * is_sour       #1

    pretty_sentence = f"""En résumé:
        -my_int : {my_int}
        -my_float : {my_float}
        -is_spicy : {is_spicy}
        -is_sour : {is_sour}
        -is_salty : {is_salty}
        -do_i_like_v1 : {do_i_like_v1}
        -do_i_like_v2 : {do_i_like_v2}"""

    print(pretty_sentence)

#exo_rappel()

my_ints = [9,8,7,6,5,4,3,2,1]
my_strings = ["a","b","c","d","e","f","g","h","i"]
my_final_list = []
for i in range(len(my_ints)):
    int_element = my_ints[i]
    str_element = my_strings[i]
    temp = str_element*int_element

    #AJOUTER A LA FIN DE LA LISTE
    my_final_list.append(temp)

#PARCOUIR chaque element (UN A UN) de la my_final_list
for i in range(len(my_final_list)):
    element = my_final_list[i]
    print(f"i_{i}; {element}")